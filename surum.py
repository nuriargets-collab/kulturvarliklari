#!/usr/bin/env python3
"""Sürüm etiketini değiştirir (Cloudflare JS/CSS'yi 7 gün önbellekte tutar): surum.py ESKI YENI"""
import subprocess, sys, os
a, b = sys.argv[1:3]; os.chdir('/home/claude/kulturvarliklari')
fs = subprocess.run(['git', 'grep', '-l', '-I', '-F', a], capture_output=True, text=True).stdout.split()
for f in fs:
    t = open(f, encoding='utf-8').read(); open(f, 'w', encoding='utf-8').write(t.replace('?v=' + a, '?v=' + b).replace("kv-" + a, "kv-" + b).replace("kv-assets-" + a, "kv-assets-" + b))
print(len(fs), 'dosya')
