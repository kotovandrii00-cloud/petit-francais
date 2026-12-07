#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
node --test tests/*.test.js
# Publish only the static website, without source PDFs or development files.
publish_commit=$(git subtree split --prefix dist main)
git push origin "$publish_commit:refs/heads/gh-pages"
