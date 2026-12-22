# TonkaGo documentation

[Read the manual](https://tonkago.github.io/TonkaGoDocs/)

This Docusaurus project assembles English Markdown from the public repositories
listed in `sources.json`. Edit the original guide in its own repository.
Each page records the exact source revision. The private Shop module is
excluded. Only the independently written public overview in `shop.md` is built.
Screenshots are deferred until the demo is approved. `screens.json` maps
planned captures to manual pages. Update the list as captures are approved.

## Build

Use Node 22, Python 3 and Git. Run `npm ci --ignore-scripts`, then
`python3 assemble.py` and `npm run build`. For sibling development checkouts
use `python3 assemble.py --local`. Generated files are ignored.
Use a clean checkout for online builds. Pushes to main and scheduled daily
builds refresh GitHub Pages. Pull requests only build. The Pages deployment
job has no repository write permission.

## Versions

The current manual tracks the beta branches. For a release, assemble from
the checked-out release commits and run `npx docusaurus docs:version VERSION`.
Review and commit the versioned docs, sidebar and versions.json together.
The public URL remains on GitHub Pages until DNS ownership is configured.
