# Reference site

A read-only, searchable view of selected ASCENDANT sheets. Markdown stays the only thing you edit.

## Run it locally
    cd site
    npm ci
    npm test
    npm run build
    npx --yes http-server dist

## Publish another file
Add its path (relative to `canons/ASCENDANT/`) to `files` in `publish.json`. Anything not listed
stays off the site. The build warns about character sheets that are not listed.

- Sections whose heading mentions private, preferences, intimacy or sexual are removed.
- `dropLines` removes every line, in every file, matching one of its patterns.
- `cut` removes an exact passage from a file. `only` publishes just the named sections.
- Private wording in ordinary text is **not** detected.

## When the build fails
The last good site stays up, and canon pushes are not blocked. The log names the file:

- **unknown table**: a price file gained a new table layout. Teach `build/prices.mjs` to read or
  ignore it.
- **no table under "Current stats"**: Phill's figures come only from that table on
  `02_Phill_Stat_Sheet.md`.
- **text to cut not found**: a passage listed in `cut` was reworded. Update `publish.json` so it is
  not published by accident.
- **does not exist**: a listed file was renamed or deleted.
