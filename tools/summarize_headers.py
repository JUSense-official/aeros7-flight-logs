#!/usr/bin/env python3
"""Build metadata/flight_index.csv from the text headers of INAV blackbox logs.

Reads only the plain-text "H name:value" header lines and the end-of-log
marker, so it needs nothing beyond the Python standard library. It does not
decode the binary flight data; use INAV's blackbox_decode or Blackbox Explorer
for that (see README.md).

Usage:  python tools/summarize_headers.py [logs_dir] [output_csv]
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "logs"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "metadata" / "flight_index.csv"

HEADER = re.compile(rb"(?:^|\n)H ([A-Za-z_ ]+?):([^\n]*)")
END = re.compile(rb"End of log \(disarm reason:(\d+)\)")
DATETIME = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:[+-]\d{2}:\d{2})?")
# INAV disarmReason_e (src/main/fc/fc_core.h)
DISARM = {0: "none", 1: "timeout", 2: "sticks", 3: "switch_3d", 4: "switch",
          6: "failsafe", 7: "navigation", 8: "landing"}
# Config lines written near the end of a complete header; if they are absent
# the header was cut short when the log was written.
CONFIG_KEYS = ("looptime", "motorOutput", "features")


def read_headers(data: bytes) -> dict:
    headers = {}
    for m in HEADER.finditer(data):
        key = m.group(1).decode("latin-1")
        headers.setdefault(key, m.group(2).decode("latin-1", "replace"))
    return headers


def summarize(path: Path) -> dict:
    data = path.read_bytes()
    h = read_headers(data)
    fields_i = [f for f in h.get("Field I name", "").split(",") if f]
    dt = DATETIME.search(h.get("Log start datetime", ""))
    dt = dt.group(0) if dt else ""
    ends = [int(x) for x in END.findall(data)]
    firmware = h.get("Firmware revision", "")
    return {
        "file": path.name,
        "size_mb": round(path.stat().st_size / 1e6, 3),
        "start_datetime": dt,
        "date": dt[:10],
        "craft_name": h.get("Craft name", ""),
        "firmware": firmware.split(" (")[0],
        "board": firmware.split(") ")[-1] if ") " in firmware else "",
        "logs_in_file": data.count(b"H Product:"),
        "main_fields": len(fields_i),
        "motor_fields": sum(f.startswith("motor[") for f in fields_i),
        "has_rc_fields": any(f.startswith("rcCommand[") for f in fields_i),
        "has_gps": "Field G name" in h,
        "looptime_us": h.get("looptime", ""),
        "header_complete": all(k in h for k in CONFIG_KEYS),
        "disarm_reason": ";".join(f"{c} ({DISARM.get(c, 'unknown')})" for c in ends),
    }


def main() -> None:
    rows = [summarize(p) for p in sorted(LOG_DIR.glob("*.TXT"))]
    rows.sort(key=lambda r: (r["start_datetime"], r["file"]))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} logs -> {OUT}")


if __name__ == "__main__":
    main()
