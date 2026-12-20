# AEROS7 flight logs

Real flight-controller logs from **AEROS71**, a quadcopter that our team at
JUSense Technology Pvt. Ltd. built and flies. The repository holds 36 raw
INAV blackbox logs (about 92 MB) recorded on four days between July and
November 2026, along with an index of every file and notes on how to read
them.

We are sharing these logs to show the kind of data we work with every day:
binary on-board logs from a real drone, with sensor, control, battery and GPS
channels, recorded in field flights. The same kind of data is the starting
point of our work on drone health monitoring, fault diagnosis and
remaining-life prediction.

## The drone and the logger

| Item | Value |
|---|---|
| Craft name (in the logs) | `AEROS71` |
| Airframe | Quadcopter (the November logs record four motor outputs) |
| Flight controller target | `SPEEDYBEEF7V3` (SpeedyBee F7 V3) |
| Firmware | INAV 9.1.0 (build of 8 July 2026) |
| Log format | INAV / Cleanflight blackbox, data version 2 |
| Control loop | 500 µs (2 kHz) |
| Logging rate | 1 in 32 loops (about 62 Hz) in July and October; 1 in 2 loops (about 1 kHz) on 6 November |
| Sensors logged | Gyroscope, accelerometer, magnetometer, barometer, GPS, battery voltage and current |

## What is in the logs

| Flight day | Logs | Size | Main channels per frame | Logging rate | What changed |
|---|---:|---:|---:|---:|---|
| 25 July 2026 | 6 | 14.2 MB | 55 | ~62 Hz | Sensors, attitude, PID terms, navigation state, GPS |
| 26 July 2026 | 4 | 1.6 MB | 55 | ~62 Hz | Same set |
| 21 October 2026 | 5 | 0.8 MB | 55 | ~62 Hz | Same set |
| 6 November 2026 | 21 | 75.8 MB | 101 | ~1 kHz | Adds stick inputs, all four motor outputs, raw gyro, gyro noise peaks and position/velocity controller terms |

Every log also carries GPS frames and "slow" frames with flight modes,
failsafe state, hardware health, IMU and barometer temperature,
sag-compensated battery voltage and the wind estimate.

The full per-file list, with start time, size, channel count and header
status, is in [`metadata/flight_index.csv`](metadata/flight_index.csv). The
channels are described in [`docs/FIELDS.md`](docs/FIELDS.md).

A few things worth knowing:

- **File names** are `LOG<number>_<DDMMYYYY>.TXT`. The number is the
  controller's own log counter, which restarts each flight day, so the date
  part keeps the names unique.
- **Times** are Indian Standard Time (UTC+05:30).
- **Very small files** (under about 25 KB, such as `LOG00007_26072026.TXT`)
  are most likely short arm-and-disarm checks on the ground rather than
  flights.
- **Disarm reason**: every log ends with disarm reason 4, which INAV records
  when the pilot disarms with the arm switch.
- **Incomplete headers**: in 20 of the 21 November logs the text header was
  cut short while it was being written to the SD card. The channel
  definitions are intact, but the craft name and the configuration lines
  (logging rate, motor range, battery scaling, PID settings and so on) are missing. Some
  tools may then fall back to default scaling for these files. The one complete
  November header, in `LOG00012_06112026.TXT`, was recorded the same evening
  with the same channel set and can be used as a reference.

## How to open the logs

The `.TXT` files are binary, not text. Open them with either of INAV's own
tools:

- **INAV Blackbox Explorer** (desktop app): open a file to see plots of
  every channel, a 3D attitude view and the GPS track.
- **`blackbox_decode`** from INAV's `blackbox-tools`: converts a log into CSV
  files (main channels, GPS and events) that can be loaded in Python, MATLAB
  or a spreadsheet:

  ```bash
  blackbox_decode logs/LOG00002_25072026.TXT
  ```

To rebuild the index from the headers (Python 3.8+, no extra packages):

```bash
python tools/summarize_headers.py
```

## Repository layout

```
logs/                      36 raw INAV blackbox logs (.TXT, binary)
metadata/flight_index.csv  one row per log, built from the log headers
docs/FIELDS.md             what the logged channels mean
tools/summarize_headers.py rebuilds metadata/flight_index.csv
```

## Why this matters for drone health monitoring

These logs contain the signals a health-monitoring system has to work from:

- vibration (`accVib`, gyro noise peaks) for propeller, motor and frame
  problems;
- battery voltage, current, sag-compensated voltage and supply impedance for
  battery ageing;
- motor outputs against attitude and rate errors for an actuator that is
  working harder than it should;
- sensor health flags, failsafe phase and temperatures for electronics and
  sensor faults.

Handling them also means dealing with what real logs look like in practice:
binary formats, logging setups that change between flight days, short
throw-away files and the odd damaged header.

## Privacy note

The logs contain GPS positions, including the home point where each flight
started. Anyone who downloads them can see where the drone was flown.

## License

The flight logs and metadata are shared under the
[Creative Commons Attribution 4.0 International license (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
The script in `tools/` is under the MIT License. See [`LICENSE`](LICENSE).

## Citation

If you use these logs, please cite:

> JUSense Technology Pvt. Ltd. (2026). *AEROS7 flight logs: INAV blackbox
> logs from a quadcopter, July to November 2026.* GitHub repository.
