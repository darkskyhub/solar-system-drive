# Solar System Drive: data-driven pages

`data/boards.json` is the one data file. Each entry in `boards` is one board (slug, object, label, note, map query,
latitude and longitude, area text, optional photo). Each entry in `objects` is a planet or other object with its
card text and image keys.

- Add a board: add an entry to `boards`, then run `python3 build_site.py` (paths at the top of each script point at the
  working copy). It writes `/objects/<slug>/`, the `/objects/` index, the home list, the nearest-board data and the
  service worker list.
- Add a photo of a board: save it as `objects/photos/<slug>.jpg`. The board page shows it automatically, with no rebuild.
- NASA images for planets and spacecraft stay in `objects/img/` and are credited in `credits`.
