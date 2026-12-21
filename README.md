# linux-battery-health

Estimate Linux battery capacity retention from power_supply counters.

Use energy_full and energy_full_design from the same /sys/class/power_supply/BAT* directory, or matching charge_full counters. This compares reported capacity, not current charge or safety.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-battery-health.py 41500 50000
```

```text
Capacity relative to design: 83.0%
```

## JSON Lines

Write battery capacity readings as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 linux-battery-health.py --jsonl 41500 50000
```

First output record

```json
{"full": 41500, "design": 50000, "retention_ratio": 0.83}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
