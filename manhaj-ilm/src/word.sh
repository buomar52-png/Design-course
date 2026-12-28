set -e
# يبني نسخة Word من الملف الأول ويفحصها. يحتاج الخط ttf/ مثبتًا لمعاينة LibreOffice
python3 m1.py; node docx_assets.js
python3 m8.py
K=$(ls -d ~/.claude/skills/synced/*/docx/scripts/office)
cd build; zip -d 8-manhaj.docx '*/' >/dev/null || true
python3 $K/validate.py 8-manhaj.docx || true
python3 $K/soffice.py --headless --convert-to pdf 8-manhaj.docx >/dev/null 2>&1
pdfinfo 8-manhaj.pdf | grep Pages; cd ..; python3 m8_check.py
cp build/8-manhaj.docx "../١- المنهج التربوي - علم يثمر عملا.docx"
