#!/bin/bash
# Build the files for the release page in dist/.
#   proposal-writing.zip             the skill in a folder (Claude, ChatGPT)
#   proposal-writing-perplexity.zip  SKILL.md at the top level (Perplexity)
#   proposal-writing.md              everything in one file, for assistants without skills
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf dist && mkdir dist
(cd skills && zip -qrX ../dist/proposal-writing.zip proposal-writing -x 'proposal-writing/evals/*' '*.DS_Store')
(cd skills/proposal-writing && zip -qrX ../../dist/proposal-writing-perplexity.zip . -x 'evals/*' '*.DS_Store')
(
  cd skills/proposal-writing
  # SKILL.md without its frontmatter, then every reference file under its own name.
  awk 'n >= 2 { print } /^---$/ && n < 2 { n++ }' SKILL.md
  for file in references/*.md; do
    printf '\n\n---\n\nFILE: %s\n\n' "$file"
    cat "$file"
  done
) > dist/proposal-writing.md
ls -l dist
