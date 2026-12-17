---
name: publish-demo
description: Commit the changes and open a pull request on GitHub.
disable-model-invocation: true
---
1. Run `python3 scripts/qa.py` on every changed site. Stop if any FAIL.
2. Show the changed files. Create a branch, commit, push, open a pull request.
3. Do not merge. Tell the owner the pull request link; merging it publishes the site.
