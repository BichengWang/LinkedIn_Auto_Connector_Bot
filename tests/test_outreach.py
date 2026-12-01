import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
from datetime import timedelta
from types import SimpleNamespace

import pytest


ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(("headline", "eligible"), [
    ("Software / AI Investor at Lightspeed", True),
    ("Partner at Andreessen Horowitz - Infrastructure & AI", True),
    ("GTM Partner at a16z | AI Infrastructure", False),
    ("Operating Partner, AI at Sequoia", False),
    ("Talent Partner at Sequoia | AI", False),
    ("AI engineer at a venture capital firm | Sequoia", False),
])
def test_ai_investor_requires_an_investment_role(headline, eligible):
    ledger = runpy.run_path(str(ROOT / ".scripts/linkedin_outreach.py"))
    search = next(s for s in ledger["CONFIG"]["searches"] if s["name"] == "ai-investors")
    assert ledger["qualifies"]({"action": "connect", "degree": "2nd", "headline": headline}, search) == eligible


def test_invite_deadline_and_rolling_cap(tmp_path, monkeypatch):
    monkeypatch.setenv("LINKEDIN_OUTREACH_HOME", str(tmp_path))
    ledger = runpy.run_path(str(ROOT / ".scripts/linkedin_outreach.py"))
    db = ledger["open_db"]()
    now = ledger["now"]()
    ledger["put"](db, "round_started_at", (now - timedelta(minutes=10)).isoformat())
    args = SimpleNamespace(kind="invite", username="recipient", reason="search", occasion=None, text=None)
    with pytest.raises(SystemExit) as stopped:
        ledger["claim"](db, args)
    assert stopped.value.code == 3
    assert db.execute("SELECT count(*) FROM actions").fetchone()[0] == 0
    for minutes, outcome in [(11, "sent"), (9, "sent"), (8, "unknown"), (7, "skipped")]:
        when = now - timedelta(minutes=minutes)
        db.execute(
            "INSERT INTO actions (username, kind, reason, day, at, outcome) VALUES (?, 'invite', 'search', ?, ?, ?)",
            (str(minutes), when.date().isoformat(), when.isoformat(), outcome),
        )
    assert ledger["invites_used"](db) == 2


@pytest.mark.skipif(not shutil.which("bun"), reason="the outreach driver runs on Bun")
def test_one_shot_records_only_new_pending_invitations(tmp_path):
    cell = """
        import { runInvitationRound } from './.scripts/linkedin_pages.js';
        const names = ['First Person', 'Second Person', 'Already Pending', 'Ambiguous Person'];
        const profiles = ['first', 'second', 'pending', 'ambiguous'];
        let searches = 0;
        const attempted = [];
        const tool = {
            mcp__linkedin_get_my_profile: async () => JSON.stringify({
                url: 'https://www.linkedin.com/in/kennethbcwang/', sections: {main_profile: 'fixture'}
            }),
            mcp__linkedin_search_people: async query => {
                if (searches++) throw new Error('end of fixture');
                const refs = names.map((text, i) => ({kind:'person', text, url:'/in/'+profiles[i]+'/'}));
                refs.push({kind:'person', text:'Ambiguous Person', url:'/in/other/'});
                refs.push({kind:'person', text:'Mutual Person', url:'/in/mutual/'});
                return JSON.stringify({
                    url: 'https://www.linkedin.com/search/results/people/?' + new URLSearchParams({
                        currentCompany: JSON.stringify([query.current_company])
                    }),
                    sections: {search_results: names.map((name, i) =>
                        [name, ' • 2nd', 'Research Scientist', i === 2 ? 'Pending' : 'Connect',
                         'Mutual Person is a mutual connection'].join('\\n')).join('\\n')},
                    references: {search_results: refs}
                });
            },
            mcp__linkedin_connect_with_person: async ({linkedin_username}) => {
                attempted.push(linkedin_username);
                return JSON.stringify({status:'connected', message:'State after send: ' +
                    (linkedin_username === 'first' ? 'pending.' : 'unavailable.')});
            }
        };
        const report = await runInvitationRound(tool);
        console.log(JSON.stringify({attempted, report}));
    """
    result = subprocess.run(
        ["bun", "-e", cell], cwd=ROOT, env={**os.environ, "LINKEDIN_OUTREACH_HOME": str(tmp_path)},
        capture_output=True, text=True, check=True,
    )
    result = json.loads(result.stdout)
    assert result["attempted"] == ["first", "second"]
    assert result["report"]["reason"] == "end of fixture"
    assert {a["outcome"]: a["n"] for a in result["report"]["actions"]} == {"sent": 1, "unknown": 1}
