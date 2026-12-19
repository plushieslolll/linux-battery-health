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

## Test

Run `python3 test_cli.py` to check the command line examples.
