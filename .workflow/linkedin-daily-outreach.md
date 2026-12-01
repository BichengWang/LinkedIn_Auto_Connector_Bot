# LinkedIn outreach

Run one round from this workspace with one signed-in account and one driver. Kenneth authorizes up to 100 targeted invitations in a rolling ten-minute window. A one-shot invitation request ends after that window or an earlier stop. The scheduled outreach round also includes the warm-ups and post engagement below.

## One-shot invitations

Run this once in an omp JavaScript eval cell with a 900-second timeout.

```js
const P = await import(process.cwd() + "/.scripts/linkedin_pages.js");
console.log(await P.runInvitationRound(tool));
```

The driver verifies the configured account, acquires the round, searches LinkedIn, sends invitations serially without notes, and closes its own round. It stops at ten minutes, a cap, an exhausted search, or a platform restriction. An in-flight submission can finish after the deadline.

Report confirmed invitations out of 100, skips, failures, unknown or open claims, and the stop reason from the returned ledger summary. Count only Pending **after** submission. A pre-existing pending invitation is a skip. An ambiguous result stays out of retries.

## Audiences

Use the searches and headline rules in `.workflow/linkedin-outreach.json`. Prioritize current frontier-lab staff, including engineering leaders, researchers and recruiters. Also include AI domain experts, engineering leaders and recruiters at large technology or sector-leading companies, and investors at major funds whose headline identifies an AI focus. Use current employment or role evidence. Skip generic CEO matches, former-employer matches, ambiguous identities, and results without Connect.

## Scheduled outreach

For the full scheduled round, load the same driver, verify `get_my_profile` matches `account_username`, then run `python3 .scripts/linkedin_outreach.py start`. On refusal, report the reason and stop. With the round acquired, repeat `await P.runInvites(browser, tool, { mcpSearch: true })` until `done`, then do the following.

- Run `P.collectWarmups(browser)`. Send one personalized introduction per new connection or recent profile viewer through `P.deliver(tool, items)`, up to ten items per cell. Message a first-degree connection only after their composer shows no prior conversation in either direction. A second- or third-degree viewer can receive a note within the same invitation window and cap. The ledger allows one warm-up per person.
- Write as Kenneth, who works on AI at Salesforce and previously worked at xAI and Uber. Use their first name and one detail from their headline. Keep it to two or three short sentences and one easy question or coffee offer. For viewers, a brief thanks for visiting is enough. Limit messages to 300 characters and invitation notes to 200. Omit pitches, referrals, links and emojis.
- Run `P.collectPosts(browser)`, then `P.engage(browser, items)` in batches of four. Prioritize frontier-lab connections, then recent connections. Like or write one specific comment about the author's point in their language, up to 300 characters. Use a like alone for a bare link or job ad. Skip sensitive posts. Omit links, tags, self-promotion and unsupported claims.
- Close the outreach tab with `P.closeTab(browser)` after browser work. If the relay disconnects, wait 60 seconds and retry the read once. Stop at sign-in, CAPTCHA or verification. If messaging returns `enter_to_send_enabled`, report that LinkedIn needs “Click Send to send.”

In a finally block, run `python3 .scripts/linkedin_outreach.py finish` for the round you started. Only `.scripts/linkedin_pages.js` may write to LinkedIn. Keep `~/.linkedin-outreach/` private. Preserve its deduplication, pause and cap decisions.
