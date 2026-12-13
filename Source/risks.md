## Failure modes

![FMEA: risk priority before and after each control](fig-fmea.svg)

| Failure mode | Mitigation |
|---|---|
| Stale rate looks current after BLE loss | Age each channel separately; test every disconnect |
| Loose belt or motion → false breaths | Fit guidance, signal-quality gate, refit prompt |
| Clock drift corrupts the test result | Start/end sync markers; repeat runs that do not align |
| Vendor change or late loan | Order or borrow sensors on Day 1, pin versions, develop on replay |
| Sole contributor unavailable | Daily reproducible snapshot and decision log |
| Wrong nearby sensor paired | Pair during fitting; check identity after reconnect |
| Identifying traces leak | Synthetic data for demos; review files before release |
| Customer changes requirements mid-way | Estimate rework, offer a same-budget scope swap, customer decides |
| Participant discomfort | Rehearsed stop; end immediately |

## Team issues: solve internally or escalate

| Issue | Handle internally | Escalate to teaching team when |
|---|---|---|
| Sensor and software work compete for hours | Time-box, reproduce with a fixture, do gate-blocking work first | Reserve cannot absorb the delay |
| Disagreement on whether a test passed | Compare with the frozen rule, run one controlled repeat | Still unresolved after the repeat |
| Missed handoff after a teammate joins | Name an owner and next check-in | Repeated misses, or within 2 working days if grading is blocked |
| Solo-team approval or equipment unresolved | Ask on Day 1, reserve substitutes | Before locking scope |
| Safety, consent or data incident | Stop, protect the participant, lock the data | Always, immediately |
