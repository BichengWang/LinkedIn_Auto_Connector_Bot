# LinkedIn profile growth — pilot workflow

**Status:** Draft for review. Designing this workflow does not authorize posts, profile edits, invitations, messages, reactions, comments, profile visits, or automation. The existing outreach workflow has its own authorization and ledger; this proposal does not change either.

## Goal and audience

Increase the number of identifiable, relevant people viewing Kenneth's LinkedIn profile, while maintaining the quality of interactions. A view is a signal of attention, not evidence of interest in a job, investment, or conversation.

Starting audience, pending Kenneth's preference:

1. Engineering leaders and technical recruiters currently at frontier AI labs or leading technology companies.
2. AI researchers and engineers at those organizations or working directly on relevant AI systems.
3. AI-focused investors at major funds and other relevant senior practitioners.

Use current role and employer evidence. Classify a visible viewer as **qualified** when their shown role and current organization support one of these groups; **other** when visible evidence does not fit; **unknown** when identity, role, employer, or access is insufficient. Do not infer identity from private-mode or semi-private details. A former employer alone does not qualify someone. Keep categories stable through the pilot and record any changes.

## Measure before acting

Once a week at the same approximate time, Kenneth opens [Who viewed your profile](https://www.linkedin.com/analytics/profile-views/) and records in a private local note:

- The date, account type, selected date window, LinkedIn's displayed total and unit, and any access or filter changes. Keep the same window throughout. Do not call this a unique-person count unless LinkedIn labels it that way.
- For the most recent seven days, the number of **distinct visible people** classified qualified, other, and unknown. Count each identifiable person once per seven-day interval; a repeat in another interval can count again. If view dates, identity, or complete coverage are unavailable, mark the count incomplete and do not estimate missing people. Record anonymous or partially visible entries separately where possible; never assume their category or deduplicate them as people.
- Qualified share = qualified / (qualified + other), with the denominator shown. Unknowns are excluded, never treated as unqualified. Report the visible sample size and whether the list is complete, truncated, or unknown. With fewer than 20 classifiable viewers, report counts as directional rather than drawing a strong conclusion.
- If displayed, the viewer source, job-title/company breakdown and profile search appearances. Treat different labels and date windows as separate metrics, not interchangeable counts.
- Activities and dates: meaningful comments, profile updates, posts, and any outreach rounds already run. Record post-level profile activity and audience demographics if LinkedIn offers them. Do not assign an individual viewer to a particular activity without direct evidence.

Store aggregate counts and activity notes privately; no names or profile URLs are needed for the scorecard. LinkedIn's displayed total, visible people, and classified sample need not reconcile because of privacy, account access, time windows, and repeated views. Do not sum overlapping rolling windows or subtract them to infer daily views.

Take a baseline now and use up to four prior comparable weekly observations if available. Otherwise collect a two-week observation baseline before changing activity; do not backfill invented data. Then run the pilot for four weeks. A past total without its date window and unit is not a baseline. Compare each pilot week with the baseline median for the same metric and window, and compare the four-week median with the baseline median. Report both the absolute difference and percentage change when the baseline is nonzero; otherwise report the absolute difference only. Results are observational: existing outreach, platform changes, seasonality, and other activity can affect them.

## Weekly operating loop

**1. Review and select.** At the start of the week, examine the scorecard and choose one audience segment and one topic where Kenneth has firsthand knowledge. Candidate topics include practical lessons on AI agents, engineering tradeoffs, and building AI products. Use public information and actual experience; never disclose confidential Salesforce, xAI, or Uber work.

**2. Make the profile useful.** Once at the start of the pilot, prepare a concise headline and About-section proposal that accurately explains Kenneth's work and relevant expertise. Check that experience and featured material are current. Show the exact proposed changes to Kenneth; he decides whether to make them. Record the date of any change so its effect is not confused with other activities.

**3. Participate where the audience already is.** Each week, identify up to five relevant posts from the target audience. Prepare up to three genuinely useful, specific comments that add an observation or question grounded in the post. Prefer a small number of meaningful contributions; skip posts without something worthwhile to say, sensitive topics, and generic praise. Kenneth reviews and posts any comments himself. Likes are optional and should reflect actual interest. Do not tag people for reach, repeat comments, or manufacture engagement.

**4. Share only a suitable milestone.** If there is an actual shipped milestone, prepare one short post announcing it and congratulating the achievement, with one link, in accordance with `~/my-code/AGENTS.md`. Show Kenneth the exact text before any publication. If there is no suitable milestone, skip the post; do not create a cadence obligation or post confidential work.

**5. Review results.** At the next weekly check, update the scorecard. Note which actions were actually taken and any relevant contextual events. Use per-post profile activity and audience demographics where available as supporting signals, not proof that a particular comment or post caused an individual view. Choose one change for the next week; avoid changing profile, topic, and activity volume at once where practical.

## Decision after four weeks

Continue an activity if the qualified-viewer median rises versus the comparable baseline and the visible sample is adequate, while total views and qualified share provide context. A fall in qualified share or a rise mainly in unclassifiable views calls for reviewing audience and activity, even if total views rise. With insufficient coverage, a small sample, or concurrent major changes, mark the result inconclusive and continue measurement rather than claiming a win. Stop an activity that feels repetitive, attracts irrelevant attention, or receives negative feedback. Do not set numeric growth targets until a comparable baseline exists.

## Boundaries and execution

- This is a manual pilot. LinkedIn says third-party software that scrapes or automates its website is prohibited. Use LinkedIn's own interface for observation and activity; do not automate profile visits to generate notifications, scrape viewer lists, use engagement pods, or inflate counts.
- Honor the current outreach rules, existing conversation checks, deduplication, caps, pauses, and shared tab/round ownership. A profile view alone is not permission to message someone. Do not run another outreach round as part of this pilot.
- Stop at a sign-in, verification, CAPTCHA, or platform restriction; do not circumvent it. Do not access private identities beyond what LinkedIn reveals.
- Do not publish, message, invite, react, comment, or change the profile under this draft. Kenneth can choose what to execute after reviewing the concrete drafts.

## Official API option

An approved Community Management API application with member consent may retrieve post analytics, including `PROFILE_VIEW_FROM_CONTENT`, for a post or aggregated posts. Use that metric as an additional aggregate signal, not a count of qualified viewers. LinkedIn lists profile analytics among the `r_member_profileAnalytics` permissions, but a supported endpoint for the overall profile-viewer count or identifiable viewer list has not been verified. Confirm application access, granted scopes, and endpoint availability before relying on them. Continue the manual viewer review for audience quality.

## Sources and measurement limits

- [LinkedIn: account differences in profile viewer analytics](https://www.linkedin.com/help/linkedin/answer/a548046/) — viewer access, filters, and reporting differ by account.
- [LinkedIn: private mode viewers](https://www.linkedin.com/help/linkedin/answer/a564182/private-mode-viewers-of-profiles?lang=en) — private viewer identities are not disclosed.
- [LinkedIn: post analytics](https://www.linkedin.com/help/linkedin/answer/a525196/viewing-analytics-for-your-shared-posts?lang=en) — post-level profile activity and demographics may be available.
- [LinkedIn: member post statistics API](https://learn.microsoft.com/en-us/linkedin/marketing/community-management/members/post-statistics) — post-attributed profile views and required permission.
- [LinkedIn: API access and permissions](https://learn.microsoft.com/en-us/linkedin/marketing/increasing-access) — Community Management access and member analytics scopes.
- [LinkedIn: automated activity](https://www.linkedin.com/help/linkedin/answer/a1341543) — third-party scraping and automation of its website are prohibited.
