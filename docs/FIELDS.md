# Logged channels

INAV writes three kinds of frames. Values are stored as raw integers; the
scale of each channel is given below where it matters. INAV Blackbox Explorer
and `blackbox_decode` apply most of these conversions for you.

## Main frames (about 62 Hz in July and October, about 1 kHz on 6 November)

| Channel | Meaning |
|---|---|
| `loopIteration`, `time` | Loop counter and time since power-on (µs) |
| `axisRate[0..2]` | Rate setpoint for roll, pitch and yaw (deg/s) |
| `axisP/I/D/F[...]` | Rate-controller P, I, D and feed-forward terms per axis |
| `gyroADC[0..2]` | Filtered gyro rate, roll/pitch/yaw (deg/s) |
| `accSmooth[0..2]` | Filtered accelerometer, X/Y/Z (1 g = `acc_1G`, 2048 in these logs) |
| `accVib` | Vibration level computed from the accelerometer |
| `attitude[0..2]` | Roll, pitch and heading (0.1 deg) |
| `magADC[0..2]` | Magnetometer, X/Y/Z |
| `BaroAlt` | Barometric altitude (cm) |
| `vbat`, `amperage` | Battery voltage (0.01 V) and current (0.01 A) |
| `rssi` | Received signal strength from the radio receiver |
| `navState`, `navFlags` | Navigation state machine and flags |
| `navEPH`, `navEPV` | Horizontal and vertical position uncertainty |
| `navPos`, `navVel`, `navAcc` | Estimated position (cm), velocity and acceleration (north, east, up) |
| `navTgtPos`, `navTgtVel`, `navTgtHdg` | Navigation targets |
| `navSurf` | Distance to the surface, when a rangefinder is used |

Added in the 6 November 2026 logs:

| Channel | Meaning |
|---|---|
| `rcData[0..3]`, `rcCommand[0..3]` | Raw stick inputs and the processed commands (roll, pitch, yaw, throttle) |
| `motor[0..3]` | Output sent to each of the four motors |
| `gyroRaw[0..2]` | Gyro rate before filtering |
| `gyroPeakRoll/Pitch/Yaw[0..2]` | The three strongest gyro noise frequencies per axis (Hz) |
| `mcPosAxis*`, `mcVelAxis*`, `mcSurface*` | Multicopter position, velocity and surface controller terms |

## GPS frames

`GPS_fixType`, `GPS_numSat`, `GPS_coord[0..1]` (latitude and longitude in
1e-7 deg), `GPS_altitude`, `GPS_speed`, `GPS_ground_course`, `GPS_hdop`,
`GPS_eph`, `GPS_epv`, `GPS_velned[0..2]`. The home position is stored
separately as `GPS_home[0..1]`.

## Slow frames (logged when they change)

Flight-mode and state flags, `failsafePhase`, receiver status
(`rxSignalReceived`, `rxFlightChannelsValid`, `rxUpdateRate`),
`hwHealthStatus`, `powerSupplyImpedance`, `sagCompensatedVBat`, the wind
estimate `wind[0..2]`, `IMUTemperature`, `baroTemperature`, extra temperature
sensors, and `escRPM` and `escTemperature` (filled only when the ESCs send
telemetry).
