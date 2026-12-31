#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Repro attempt for the Python input-on-write-only-stream failure.
import os, subprocess, tempfile, textwrap
src = """import sys
sys.stdin = open('BUS.INP', 'r')
sys.stdin = open('BUS.OUT', 'w')
n, h = map(int, input().split())
print(n, h)
"""
d = tempfile.mkdtemp(prefix='repro60_')
open(os.path.join(d, 'Main.py'), 'w').write(src)
open(os.path.join(d, 'BUS.INP'), 'w').write('5 10\n3 1\n')
p = subprocess.run(['python3', 'Main.py'], cwd=d, capture_output=True, text=True)
print('returncode', p.returncode)
print('stdout', repr(p.stdout))
print('stderr', p.stderr)
