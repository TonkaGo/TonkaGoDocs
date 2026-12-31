# TonkaGo documentation

[Read the manual](https://docs.tonkago.com/)

This Docusaurus project assembles English Markdown from the public repositories
listed in `sources.json`. Edit the original guide in its own repository.
Each page records the exact source revision. No guide is written here, only
`intro.md`. A repository contributes its `README.md` as the first page of its section
and every file in `docs/`. An optional `sidebar_position` sets the order.
Name a new repository in `sources.json` and in `sidebars.js`.
`screens.json` maps manual pages to English screenshot descriptions.
Place approved PNG files in `static/screens/<section>-<page>.png`.
The assembler displays the screenshot after the introduction and retains a
placeholder for missing images. Capture the English demo with fictional data.
Always use Studio light mode for the demo and all manual screenshots.
Check both the workspace and embedded bundle before capturing.
Review every frame for credentials, identifiers and personal information before publishing.

Use `figures.json` for additional examples under exact level-two headings.
Each entry needs a PNG filename in `static/screens` and an English caption.
The assembler checks heading names and files. Keep the three linked previews
in `intro.md` synchronized with the manual. The delivery schedule and results
examples use simulated browser responses without any live campaign.

## Security updates

Every TonkaGo server reads `static/security.json` once a day at
`https://docs.tonkago.com/security.json`. **Never move or rename this file.** It names
the version of each part that closed the last security hole. Change it only as the
last step of [publishing a fix](https://github.com/TonkaGo/TonkaGoCore/blob/main/docs/security.md#for-maintainers-publish-a-fix).

## Released versions

`assemble.py` writes `static/releases.json` from the version tags of the repositories.
Every server reads it once a day at `https://docs.tonkago.com/releases.json` and shows
administrators when an update is available. **Never move or rename this file.** It is
generated, so nobody edits it. The daily build picks up a new release. To announce one
at once, start the workflow **Documentation** by hand.

## Editorial and form guides

[Form builder](https://docs.tonkago.com/Forms/usage/) ·
[Page checks](https://docs.tonkago.com/Studio/editor-checks/)

![Page checks in Studio](https://raw.githubusercontent.com/TonkaGo/TonkaGoStudio/417b0993d0c3fc814eb91e0d86141c158634d5ac/docs/images/page-quality.png)

Keep the original PNG in the source repository under `docs/images/`.
The assembler links these screenshots at the exact source commit. The
central manual needs no duplicate upload for these images.

## Build

Use Node 22, Python 3 and Git. Run `npm ci --ignore-scripts`, then
`python3 assemble.py` and `npm run build`. For sibling development checkouts
use `python3 assemble.py --local`. Generated files are ignored.
Use a clean checkout for online builds. Pushes to main and scheduled daily
builds refresh GitHub Pages. Pull requests only build. The Pages deployment
job has no repository write permission.

## Search

The production build creates a local English full-text index with the
public pages under `/TonkaGoDocs/`. The browser downloads the index and
searches locally. To verify a release, serve the production build and
search for `SMTP` and `pagination`. Check that the results open the relevant
section inside the project base path. The development server does not
generate the production index.

## Versions

The current manual tracks the main branches. For a release, assemble from
the checked-out release commits and run `npx docusaurus docs:version VERSION`.
Review and commit the versioned docs, sidebar and versions.json together.
The public URL remains on GitHub Pages until DNS ownership is configured.
