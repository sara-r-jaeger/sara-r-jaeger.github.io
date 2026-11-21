# Source for sara-r-jaeger.github.io

These files generate the website. Visitors never see this folder's contents directly.

- `publications.json` – every published journal article, book and book chapter (text as in the Word list, plus DOI).
- `paper_summaries.json` – papers that have their own page: title, authors, journal, DOI, keywords and the approved summary.
- `paper_summaries.json` entries carry `"reviewed": true/false`; unreviewed pages show a “draft, not yet checked by the author” note. `review_batch` records which review batch a summary came from.
- `errata.json` – errata and corrigenda. These are listed only in the Word publication list, not on the website.
- `themes.py` – the theme headings and the title words used to sort papers into them.
- `build_site.py` – rebuilds the whole site from the files above (run `python3 source/build_site.py`; it writes the pages into the folder above `source`).

To add a new paper: add it to `publications.json` (and, if it gets a summary page, to `paper_summaries.json`), run the build, and upload the changed files.
