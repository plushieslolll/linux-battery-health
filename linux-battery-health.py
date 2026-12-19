#!/usr/bin/env python3
"""Estimate Linux battery capacity retention from power_supply counters"""
import argparse
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('full',type=int)
p.add_argument('design',type=int)
a = p.parse_args()
if a.design<=0 or a.full<0:
    p.error('Need a positive design value and a nonnegative full value')
print(f'Capacity relative to design: {a.full/a.design:.1%}')
