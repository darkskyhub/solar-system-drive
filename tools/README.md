# Solar System Drive: data-driven pages

`data/boards.json` is the one data file. Each entry in `boards` is one board (slug, object, label, note, map query,
latitude and longitude, area text, optional photo). Each entry in `objects` is a planet or other object with its
card text and image keys.

- Add a board: add an entry to `boards`, then run `python3 build_site.py` (paths at the top of each script point at the
  working copy). It writes `/objects/<slug>/`, the `/objects/` index, the home list, the nearest-board data and the
  service worker list.
- Add or swap a photo of a board: put the picture in the photos-in folder, add its line to `photo-map.json` (board slug, credit, optional crop) and run `photo_import.py` then `build_site.py`. The importer strips location data, resizes for phones and writes the page photo and a thumbnail. Credit is `null` for Mark's own photos or e.g. `"Google Maps"`, shown as the image credit. A real `objects/photos/<slug>.jpg` placed on the site is also shown first on that board's page.
- NASA images for planets and spacecraft stay in `objects/img/` and are credited in `credits`.
