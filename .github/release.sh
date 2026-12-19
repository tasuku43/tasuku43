#!/usr/bin/env bash
set -euo pipefail

# Do not publish an old manual run over a newer main.
git fetch origin main --tags
if [[ "$(git rev-parse FETCH_HEAD)" != "$GITHUB_SHA" || "$(git rev-parse HEAD)" != "$GITHUB_SHA" ]]; then
  echo 'main has changed. Start a new release from main.' >&2
  exit 1
fi

tag="$(TZ=Asia/Tokyo date +%Y%m%d).${GITHUB_RUN_NUMBER}"
if git show-ref --verify --quiet "refs/tags/$tag"; then
  echo "Tag $tag already exists. Retry Profile Pages on that tag instead." >&2
  exit 1
fi

git config user.name 'github-actions[bot]'
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'
git add -- resume.md portfolio.md
if ! git diff --cached --quiet; then
  git commit -m "Update generated profile for $tag" -- resume.md portfolio.md
fi
git tag -a "$tag" -m "Publish profile $tag" HEAD
git push --atomic origin HEAD:refs/heads/main "refs/tags/$tag"

echo "tag=$tag" >> "$GITHUB_OUTPUT"
echo "Released $tag at $(git rev-parse HEAD)" >> "$GITHUB_STEP_SUMMARY"
