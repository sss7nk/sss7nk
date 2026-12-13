# 月夜 · Moonlit rooftop

The palette follows the hair ribbon and the mountain silhouettes. The small red seal combines a 7 with a horizontal stroke. The opening and closing scenes share a moon and a few falling petals.

## Editing

- **Scenery** — edit the bay, railway and studio in src/valley.py. Rebuild both src/chapters.py and src/focus.py from the repository root. The two sizes share the same landscape. The profile uses a single line break inside each sequence so its scenes stay close together.
- **Lettering** — fixed heading outlines use [Cormorant SemiBold and SemiBold Italic](https://github.com/CatharsisFonts/Cormorant/tree/016784836d2ad47bc4c62b7f504a0a5875d85aeb/fonts/ttf), copyright 2015 the Cormorant Project Authors, [SIL Open Font License 1.1](https://github.com/CatharsisFonts/Cormorant/blob/016784836d2ad47bc4c62b7f504a0a5875d85aeb/OFL.txt). Only the finished lettering is stored in src/lettering.py. To redraw a heading, edit TITLES in src/typeset.py and the matching label in its renderer. Run `python -B src/typeset.py /path/to/ttf` with Pillow and PyMuPDF available, then regenerate the affected panels. All regular builds including the daily refresh use the standard library only. Unlisted titles use the serif fallback.

- **Moon phases and toolkit** — edit `chapter()`, `LANGUAGES` and `GROUPS` in src/chapters.py and run `python -B src/chapters.py`. Add new language marks in `icon()`. Rows expand automatically. Phones use four languages per row and two tool groups per row. Keep the alternate text and the plain text section in README.md in sync.

- **Development areas** — edit the labels and drawings in src/focus.py and run `python -B src/focus.py`. The two layouts use the same content. The stack in README.md describes tools used across projects. The language chart only describes the linked public code.

- **Copy and links** — edit README.md. Each project image links to its public repository.
- **Illustrations** — src/cel.jpg is the 3:1 banner and src/portrait.jpg is the separate square avatar. Both were generated for this profile. Upload the portrait in GitHub profile settings when changing it.
- **Motion and cards** — edit src/art.py and run `python -B src/art.py` from the repository root. Commit the regenerated files in assets. Realign the moon glow if you change the composition. Wide and narrow project cards are generated together. Motion respects reduced-motion settings.
- **Stats** — run `python -B src/activity.py` with internet access or use the Moonlight workflow on main. Python 3.10+ and its standard library are sufficient.

## Adding a project

The calendar picks up new public, owned, non-fork repositories automatically. To feature another app, duplicate a linked picture in README.md and point both image sizes at its artwork. To include it in the lower chart, add its exact public repository name once to `PROJECTS` in src/activity.py. The app count is automatic. Update the chart description and the list below. The workflow refreshes on changes to that script.

## Activity

All statistics use anonymous GitHub REST requests. Only the aggregate graphic is saved.

### Public GitHub activity

The top panel counts public, non-fork repositories owned by sss7nk, including this profile. Each blossom marks a day with commits attributed to sss7nk on their default branches, grouped by author date in UTC. The calendar spans 14 complete Monday-first weeks and the current week through Sunday. The last week is still in progress. Active days count distinct dates with at least one such commit. Empty squares indicate no recorded activity. Pink, rose and cream mark 1–2, 3–5 and 6+ commits respectively.

GitHub's own contribution calendar also includes other kinds of contributions. This panel omits issues, reviews, pull requests as such, private contributions and automation by bots. A new public repository enters this total automatically. No repository list, raw events, commit messages or author contact details are published in the graphic.

### Selected projects

The lower panel uses only [SenkifyMH](https://github.com/sss7nk/SenkifyMH) and [Telegram Wrapped](https://github.com/sss7nk/Telegram-Wrapped). The profile repository is excluded here.

Each lantern covers three hours starting at the hour shown in UTC. For each default branch, the chart takes up to 100 recent commits and counts those GitHub attributes to sss7nk by author time. This is a distribution by time of day, not the GitHub contributions calendar. Releases include public previews, up to 100 per app. Language percentages use the combined GitHub language byte totals. Other groups all but the top four languages.

Every day at 04:23 UTC the scheduled job checks for changes. Only assets/activity.svg can be updated by the publishing command. If the requests fail, the previous image stays in place. GitHub may pause scheduled jobs after inactivity. The workflow can be restarted from the Actions tab.
