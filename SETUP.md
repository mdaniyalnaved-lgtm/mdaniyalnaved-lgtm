# Install DANIYAL.OS

This is a GitHub profile README, not a real operating system. No paid services and no external image-hosting services are needed.

## Publish from Windows (PowerShell)

1. Create a new **public** repository at https://github.com/new with the exact name `mdaniyalnaved-lgtm`. Do **not** initialize it with a README, license or gitignore if using the commands below.
2. Extract the ZIP, open the extracted `daniyal-os` folder in File Explorer, and open PowerShell there (or open a terminal from VS Code). Confirm you are in the folder containing `README.md`, `assets`, `scripts` and `.github`.
3. Run:

```powershell
git init -b main
git add .
git commit -m "Boot DANIYAL.OS"
git remote add origin https://github.com/mdaniyalnaved-lgtm/mdaniyalnaved-lgtm.git
git push -u origin main
```

4. Open https://github.com/mdaniyalnaved-lgtm. The README should appear on your profile automatically.
5. Open the new repository's **Actions** tab. If needed, enable workflows, select **Refresh DANIYAL.OS telemetry**, then **Run workflow**. It also runs daily and on changes to the generator. The workflow uses GitHub's automatic repository token with `contents: write`. No personal access token or extra secret is necessary for the REST metrics.
6. If statistics stay unavailable, check the workflow run logs and repository **Settings → Actions → General**. Repository or account policy must permit the workflow's requested write access. Never paste tokens into the README, source code, or a commit.

If the profile repository already exists, clone it first, then copy the ZIP's contents into it (review any existing files before replacing them), commit and push. Do not force-push.

## What's live?

- Custom animated SVG artwork, hosted inside the repository. A static first frame remains meaningful if animation is unsupported or reduced motion is enabled.
- Clickable featured cards link to actual public repositories.
- Expandable native GitHub Markdown sections.
- Public repository count, followers, stars across Recall and SiteDoctor, and refresh date are updated via the GitHub API. No fabricated initial data are included.
- Contribution city: optional GitHub GraphQL calendar, drawn from actual daily counts from the most recent 13 calendar weeks (the current week may be incomplete). If the workflow token cannot retrieve the calendar, the panel honestly displays an offline message instead of inventing contributions. Public and private visibility is decided by GitHub; do not treat this as a complete record of all work.
- SHURAI is described as in development and not linked, because its public repository was not verified.

Animations are decorative. GitHub README files do not execute arbitrary JavaScript or accept real terminal input.

## Edit and test locally

Requires Python 3.10+; no pip install needed. Run these commands from the repository root:

```powershell
python scripts/design.py
python -m unittest discover -s tests -v
```

Edit `README.md` for your bio and links, `scripts/design.py` for the custom artwork, and `scripts/refresh.py` for the telemetry generator. `python scripts/refresh.py` can refresh the REST data without a token (subject to GitHub API rate limiting); the contribution calendar is optional and needs a GitHub token with sufficient access. The automatic workflow supplies its own token. A failed REST request preserves the previous SVG and reports a workflow failure rather than publishing invented metrics. A failed optional calendar request only affects the calendar panel.
