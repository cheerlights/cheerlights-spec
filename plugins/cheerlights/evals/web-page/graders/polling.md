---
type: llm
weight: 1
---

Pass when, if the page polls, it waits at least 15 seconds between requests and keeps the last color when a request fails; or when it does not poll at all.
Fail when it polls more often than every 15 seconds, or blanks the background on a failed request.
