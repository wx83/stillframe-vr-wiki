![System architecture](architecture.png)

## Interfaces

| Link | Implementation |
|---|---|
| H10 → PC | BLE Heart Rate Service 0x180D / 0x2A37, Python collector |
| Belt → PC | Vernier `godirect` Python library, force channel, 100 ms period |
| Bridge → Unity | JSON over UDP 127.0.0.1:45731, 1 Hz, `null` when unavailable |
| Unity → bridge | Start / Stop over loopback TCP; bridge clears buffers, then acknowledges |
| Unity → headset | OpenXR runtime on the PC, tethered headset |

## Breathing-rate estimator

![Breathing-rate pipeline on a synthetic 30 s window](fig-breathing.svg)

## What the panel shows for each channel

![Channel state machine](fig-states.svg)

## Integration order

1. Bring up each sensor alone; record firmware and measured sample rate.
2. Run both together on the PC for 20 minutes.
3. Develop Unity against recorded replays; add the real headset last.
4. Freeze the code, then compare against independent references.
