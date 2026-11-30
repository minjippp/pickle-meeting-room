#!/usr/bin/env python3
"""index.html 안의 <script> 블록을 뽑아 JS 문법을 검사한다."""
import re
import sys

import esprima

path = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
html = open(path, encoding='utf-8').read()

blocks = re.findall(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', html, re.S)
if not blocks:
    print('no inline script found')
    sys.exit(1)

fail = False
for i, js in enumerate(blocks):
    try:
        esprima.parseScript(js, {'tolerant': False, 'loc': True})
        print(f'script #{i + 1}: OK ({len(js)} chars)')
    except Exception as e:
        fail = True
        print(f'script #{i + 1}: SYNTAX ERROR -> {e}')

sys.exit(1 if fail else 0)
