#!/usr/bin/env bash
# Construit puis publie l'Atlas sur https://atlas.benross.ch
set -euo pipefail
cd "$(dirname "$0")"
python3 build.py
sudo cp /var/www/atlas/index.html "/var/www/atlas/index.prev.html"
sudo install -m 644 -o www-data -g www-data dist/index.html /var/www/atlas/index.html
echo "Publié. Version précédente : /var/www/atlas/index.prev.html"
