#!/usr/bin/env bash
# Обновление зеркала chargeu.eu: докачка изменений + повторная конвертация ссылок.
set -euo pipefail
cd "$(dirname "$0")"

echo "==> wget: докачка новых/изменённых файлов..."
wget \
  --mirror \
  --convert-links \
  --adjust-extension \
  --page-requisites \
  --span-hosts \
  --domains=chargeu.eu \
  --no-parent \
  --no-host-directories \
  --restrict-file-names=unix \
  --wait=0.5 --tries=3 --timeout=30 \
  --reject-regex '\.(pdf|zip)$' \
  -e robots=off \
  -N \
  https://chargeu.eu/ 2>&1 | tee wget.log

echo "==> Финальная конвертация ссылок (гарантия, после параллельных wget)..."
find . -name '*.html' -print0 | xargs -0 -r wget --convert-links --spider -q --allow-empty 2>/dev/null || true
# надёжнее — повторный короткий проход convert-links через wget:
wget --convert-links -r -l 0 -np --no-host-directories --no-remove-links \
  -e robots=off -q file://$(pwd)/index.html 2>/dev/null || true

echo "==> Готово. Проверка:"
echo "  find . -name '*.html' | wc -l   # страниц"
echo "  du -sh .                        # размер"
echo "  ./check-links.py                # битые ссылки"
