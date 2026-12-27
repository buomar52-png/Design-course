#!/bin/bash
# بناء الملفات الثلاثة: يحتاج python3 و Playwright. الناتج في build/
# (check.py اختياري: مطابقة الاقتباسات، ويحتاج نصوص الصفحات المقروءة من تراث)
set -e
python3 m3.py && node render.js 1-manhaj 2-istizada 3-maraji
