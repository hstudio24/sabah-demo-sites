# Web business starter kit

## Setup once (computer)
1. Install Git, Python 3, and Claude Code (needs Claude Pro or higher).
2. `pip install playwright && python3 -m playwright install chromium` (if the download fails, set `CHROME_PATH` to your installed Chrome)
3. Create a GitHub repo, upload these files (including the hidden `.claude` and `.github` folders).
4. GitHub: Settings > Pages > Source: **GitHub Actions**.
5. In the repo folder run `claude`, then:
```
/plugin install frontend-design@claude-plugins-official
/plugin install playwright@claude-plugins-official
/plugin install code-review@claude-plugins-official
/plugin install commit-commands@claude-plugins-official
/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```
6. Optional, for `@claude` on GitHub: run `/install-github-app`.

## Daily use
| You want | Type in Claude Code |
|---|---|
| New demo | fill `briefs/name.md`, then `/new-demo name` |
| Change something | `/update-demo name: ...` |
| Find bugs | `/qa-demo name` |
| Publish | `/publish-demo`, then merge the pull request |

From your phone: open a GitHub issue containing `@claude` and your request.

Without Claude Pro: keep generating in Gemini, paste CLAUDE.md into the prompt, upload the file to `sites/name/index.html`. The QA check and publishing still run.

Each demo is published at `https://<your-username>.github.io/<repo>/<slug>/`.
