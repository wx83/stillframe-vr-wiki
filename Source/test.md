## Requirement coverage

![Traceability matrix: requirements R1–R9 against tests T1–T6](fig-trace.svg)

## Tests

| Test | How | Pass when |
|---|---|---|
| T1 Bench & physical | Parser fixtures, 10 s force run, 20 min dual-sensor run, strap release | All fixtures decode; 95–105 samples / 10 s; 20 min connected |
| T2 Signal replay | Synthetic HR 45–150 bpm, breathing 8–30 br/min, gaps, flatline, clipping | Within R1/R2 error; first reading ≤ 31 s; bad input → null |
| T3 Fault injection | Unplug each sensor, stop the bridge, replay old packets (5× each) | Affected value cleared ≤ 3 s; other channel keeps updating |
| T4 Reference agreement | 3 volunteers × 2 seated conditions × 3 min vs ECG and observed breaths | HR MAE ≤ 5, RR MAE ≤ 2, coverage ≥ 90 % for every person and condition |
| T5 Task validation | Volunteers read both values, explain a dropout, press End | All tasks done unprompted; End hides values ≤ 2 s |
| T6 Privacy inspection | Inspect sockets, files and buffers after a session | Loopback only; no physiology written to disk |

Thresholds are frozen before any acceptance data is collected. A failure opens an issue; the test is repeated after the fix and both results are kept.
