# LinkedIn monthly catch-ups

Kenneth’s standing authorization (2026-10-24) covers LinkedIn’s exact preset on each [Catch Up](https://www.linkedin.com/mynetwork/catch-up/all/) card, once per connection and occasion, including existing conversations. Work alone. Use the driver for every send.

Wait for any outreach round using the same tab to finish. Use OMP JavaScript eval with the Chrome relay and LinkedIn MCP.

1. Load `const P = await import(process.cwd() + "/.scripts/linkedin_pages.js")`. Run `const items = await P.collectCatchups(browser)` (600 s). If OMP cannot find its local relay, reload the enabled OMP extension in Chrome and retry collection once.
2. Starting at `i = 0`, run `await P.deliver(tool, items.slice(i, i + 10))` (900 s per cell). Keep each result and advance by 10 until done. Stop the round on any `stop: true`. Never retry a refused or `unknown` write.
3. Always run `await P.closeTab(browser)`. Report counts by occasion type and outcome. Count a send only when the driver returns `outcome: "sent"`. If collection fails, report the error, zero attempts and an unknown number due.

For sign-in, captcha or verification, stop and ask Kenneth to finish it. For `enter_to_send_enabled`, ask him to select “Click Send to send”. Keep the personal ledger in `~/.linkedin-outreach/`.
