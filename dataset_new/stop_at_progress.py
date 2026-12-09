#!/usr/bin/env python3
"""Stop a specific background write-up downloader after a metadata threshold."""

import argparse
import math
import os
import signal
import time
from datetime import datetime, timezone
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pid", type=int, required=True)
    parser.add_argument("--metadata", type=Path, required=True)
    parser.add_argument("--total", type=int, required=True)
    parser.add_argument("--percent", type=float, required=True)
    args = parser.parse_args()
    if args.total <= 0 or not 0 < args.percent <= 100:
        parser.error("total must be positive and percent must be in (0, 100]")
    target = math.ceil(args.total * args.percent / 100)
    print("Waiting for {}/{} metadata records ({}%); downloader PID {}.".format(
        target, args.total, args.percent, args.pid), flush=True)
    while True:
        proc = Path("/proc") / str(args.pid) / "cmdline"
        try:
            command = proc.read_bytes().replace(b"\0", b" ").decode(errors="replace")
        except FileNotFoundError:
            print("Downloader exited before threshold.", flush=True)
            return
        if "dataset_new/download_full_text.py --all --github" not in command:
            print("PID no longer belongs to the expected downloader; not signaling.", flush=True)
            return
        count = sum(1 for _ in args.metadata.glob("*.json"))
        if count >= target:
            os.kill(args.pid, signal.SIGTERM)
            print("{}: sent SIGTERM to PID {} at {}/{} ({:.2f}%). Resume later with "
                  "the same --all --github command.".format(
                      datetime.now(timezone.utc).isoformat(), args.pid, count, args.total,
                      100 * count / args.total), flush=True)
            return
        time.sleep(10)


if __name__ == "__main__":
    main()
