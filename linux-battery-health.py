#!/usr/bin/env python3
"""Estimate Linux battery capacity retention from power_supply counters"""
import json
import argparse
import sys
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('full', type=int, nargs='?')
p.add_argument('design', type=int, nargs='?')
p.add_argument('--uevent', action='store_true',
               help='Read /sys/class/power_supply/BAT0/uevent from stdin')
p.add_argument('--jsonl', action='store_true', help='Write one JSON object per result')
a = p.parse_args()
if a.uevent:
    if a.full is not None:
        p.error('Choose either --uevent or two explicit counters')
    fields = {}
    for line in sys.stdin:
        key, sep, value = line.strip().partition('=')
        if sep:
            fields[key] = value
    for unit in ('ENERGY', 'CHARGE'):
        key = f'POWER_SUPPLY_{unit}_FULL'
        if key in fields and key + '_DESIGN' in fields:
            try:
                a.full = int(fields[key])
                a.design = int(fields[key + '_DESIGN'])
            except ValueError:
                p.error('Invalid battery counter')
            break
    else:
        p.error('Missing matched FULL and FULL_DESIGN counters')
elif a.design is None:
    p.error('Pass full and design or use --uevent')
if a.design<=0 or a.full<0:
    p.error('Need a positive design value and a nonnegative full value')
if a.jsonl:
    print(json.dumps({
        'full': a.full,
        'design': a.design,
        'retention_ratio': a.full / a.design,
    }, allow_nan=False))
else:
    print(f'Capacity relative to design: {a.full/a.design:.1%}')
