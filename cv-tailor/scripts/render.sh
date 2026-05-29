#!/usr/bin/env bash
# Render CV HTML → ATS-safe PDF via headless Chrome.
# Usage: render.sh <html_input> <pdf_output>

set -euo pipefail

HTML_IN="${1:?HTML input path required}"
PDF_OUT="${2:?PDF output path required}"
TMP_PROFILE="C:\\tmp\\cpdf-$RANDOM-$$"

CHROME="/c/Program Files/Google/Chrome/Application/chrome.exe"
if [[ ! -f "$CHROME" ]]; then
  echo "Chrome not found at $CHROME" >&2
  exit 1
fi

# Convert MSYS path → Windows file:/// URL if needed
case "$HTML_IN" in
  /c/*) HTML_URL="file:///C:/${HTML_IN#/c/}" ;;
  /*)   HTML_URL="file://$HTML_IN" ;;
  *)    HTML_URL="file:///$HTML_IN" ;;
esac

"$CHROME" \
  --headless=new \
  --disable-gpu \
  --no-sandbox \
  --no-pdf-header-footer \
  --user-data-dir="$TMP_PROFILE" \
  --print-to-pdf="$PDF_OUT" \
  "$HTML_URL"

EXIT=$?
rm -rf "$TMP_PROFILE" 2>/dev/null || true

if [[ -f "$PDF_OUT" ]]; then
  SIZE=$(wc -c < "$PDF_OUT")
  echo "OK: $PDF_OUT ($SIZE bytes)"
else
  echo "FAIL: PDF not generated (exit=$EXIT)" >&2
  exit 1
fi
