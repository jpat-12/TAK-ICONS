# CLAUDE.md: TAK-ICONS

Facts the code can't show. Install steps and the icon list: README.md. Credits: SOURCES.md.

## Framework
Work here follows the TAK-Template-AgentWorkspace framework (its root CLAUDE.md). Run the
template's secret-scan preflight and stage files by name before every commit. Pull requests
go into `dev`, never `main`. Branch names: `feat/`, `fix/`, `bug/`, `sec/` or `req/` plus
1 to 4 words.

## Build environment
- Python 3 standard library only.
- `python3 scripts/build_iconsets.py` rebuilds both zips in `dist/`. Never edit or re-zip
  them by hand. The output is repeatable, so an unexpected change in `dist/` is a real change.
- `python3 scripts/build_iconsets.py --check` only reports whether `dist/` is current.
- Tests: `python3 -m unittest discover -s tests`. CI does not run them, so run them yourself.

## Never change what markers point at
- A marker stores `<uid>/<iconset name>/<file name>`. Never change an iconset UID or name, and
  never rename or delete a released icon, even a misspelled one (`PLT SIgnal.png`).
- The Incident Icons UID and file names are also hard-coded in other TAK projects.
- The tests protect only the Incident Icons UID and names. Nothing catches a changed User
  Icons UID or file name, so check those by eye.
- A new incident icon also goes in `RELEASED_INCIDENT_ICONS` in the tests, the README table
  and SOURCES.md (where it came from).

## Versioning
- Each iconset has its own whole-number version in `ICONSETS` in `scripts/build_iconsets.py`.
  Raise it by 1 when any icon in that set changes; there is no PATCH number here.

## Never run without Jon asking
- Anything that pushes, tags or publishes a release.

## Done means
- `dist/` rebuilt and committed with the PNG change; tests pass.
- Secret-scan preflight clean.
