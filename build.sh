#!/bin/sh
# Wraps voicing-lens.html (the page body, also published as a claude.ai artifact) into index.html for the web app.
set -e
cd "$(dirname "$0")"
{
  printf '%s\n' '<!doctype html>' '<html lang="en">' '<head>' \
  '<meta charset="utf-8">' \
  '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">' \
  '<meta name="apple-mobile-web-app-capable" content="yes">' \
  '<meta name="mobile-web-app-capable" content="yes">' \
  '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">' \
  '<meta name="apple-mobile-web-app-title" content="Voicing Lens">' \
  '<meta name="theme-color" content="#0b1016">' \
  '<link rel="manifest" href="manifest.webmanifest">' \
  '<link rel="apple-touch-icon" href="icons/icon-180.png">' \
  '<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui,sans-serif}[hidden]{display:none!important}img{max-width:100%}</style>' \
  '</head>' '<body>'
  cat voicing-lens.html
  printf '%s\n' '</body>' '</html>'
} > index.html
echo "built index.html"
