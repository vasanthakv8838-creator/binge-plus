#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")/../web"
python3 -m http.server 8080
