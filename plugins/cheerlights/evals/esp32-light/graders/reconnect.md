---
type: llm
weight: 1
---

Pass when the sketch both (a) reconnects to the broker after the connection drops and subscribes again after each reconnect, and (b) does not make a separate HTTP request for the first color, relying on the broker's retained message instead.
Fail when either is missing.
