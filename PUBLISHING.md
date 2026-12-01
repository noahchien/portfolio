# Portfolio publication and backup

The GitHub profile README is maintained in `noahchien/noahchien`. The detailed public cases and bilingual site are maintained here. Company source code, original private resumes, and unpublished novel manuscripts are not part of this repository.

## Editing and checking

- Edit the Chinese homepage in `docs/index.html` and add any new translations to `scripts/translations.en.json`.
- `python scripts/build-english.py` generates the English homepage.
- `python scripts/build-career-summary.py` generates both printable career summaries.
- `python scripts/check-bilingual.py` checks language switches and local links.
- `python scripts/package-site.py` writes the complete static website and its manifest under ignored `.publish/`.
- `python scripts/sync-profile.py` updates the two READMEs in an existing sibling `profile/` checkout. Review and commit that repository separately.

## Publishing

An ordinary push to `main` checks and packages the site but does not deploy it. Add `[發布網站]` to the latest main commit message to request publication, or run **Portfolio publication** manually on `main` with `publish=true`. Running it manually with `publish=false` only verifies the site.

GitHub Pages remains the primary public website at https://noahchien.github.io/portfolio/ . Pages uses GitHub Actions, rather than automatic branch publication. All actions use GitHub-hosted runners; the Mac is not required to be online.

After a successful Pages deployment, the workflow creates a `portfolio-<full-source-SHA>` release with:

- `portfolio-site.zip`: identical bytes to the deployed static website, with index.html at its root;
- `portfolio-site.zip.sha256`: SHA-256 of the archive;
- `release-manifest.json`: source repository and commit, archive hash, and every file's relative path, size and SHA-256.

The Mac backup downloads successful release assets, verifies them, and switches an independent static website atomically. An unavailable Mac does not block Pages. The last three successful release packages are kept; source Git history and release tags are retained. A failed build or Pages deployment does not create a successful release package.

## Restoring

To restore a previous published version on the backup server, select a retained release, verify its archive and per-file hashes, and switch the served release directory. To republish its content on the primary website, restore the desired content into a new reviewed `main` commit and publish it; no forced history rewrite is needed.

Git backup, website deployment, and the GitHub profile README are different operations. A saved source commit alone is not evidence that a website has deployed or the Mac has synchronized it.
