#!/bin/bash
# بناء الملفات الثلاثة: يحتاج python3 و Playwright. الناتج في build/
# (check.py اختياري: مطابقة الاقتباسات، ويحتاج نصوص الصفحات المقروءة من تراث)
set -e
# athar.json: نصوص أمثلة السير (يستخرجها athar.py)، وتوزعها m5.py على الصفحات
python3 m3.py && node render.js 1-manhaj 2-istizada 3-maraji
# مقتطفات مدارج السالكين (النصوص في madarij.json يستخرجها madarij.py)
python3 m6.py && node render.js 6-madarij
# النسخة العصرية من المنهج التربوي
python3 m4.py && node render2.js 4-manhaj-modern
# المنهج التربوي الجديد (الملف السادس)، يعيد استعمال غلاف m1.py وصفحتي الأهداف والمدخل
python3 m7.py && node render.js 7-manhaj-jadid
