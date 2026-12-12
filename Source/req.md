## L0 and L1 requirements

![L0 mission requirements traced to L1 system requirements](fig-requirements.svg)

## Subsystem block diagram

![Block diagram: two wearable sensors, PC acquisition bridge and Unity VR client](architecture.png)

## Subsystem requirements

| ID | Subsystem | Input → output | Requirement |
|---|---|---|---|
| H1 | Heart-rate acquisition | H10 BLE packet → beats/min | Parse 8- and 16-bit HR fields; drop reading on lost contact |
| H2 | Breathing acquisition | Belt force → 10 samples/s | 95–105 samples per 10 s before integration |
| H3 | Fit and power | Internal batteries → both sensors | No cables on the body; H10 CR2025 3 V, belt charged off-body; tool-free release |
| S1 | Estimator | 30 s force window → breaths/min or null | ≥ 90 % samples, ≥ 3 peaks, no gap > 1 s; reset on reconnect |
| S2 | Bridge | Estimates → 1 Hz UDP datagram | Session ID + sequence; reject old or repeated packets; loopback only |
| S3 | VR client | Datagram → headset panel | Dash + reason for missing data; expire stale values every frame |
| S4 | Session control | End button → stop | Close sensors and clear buffers, even with both sensors offline |

Trade study: see [Pugh matrix & utility](trade.html). Use cases: see [CONOPS](conops.html).
