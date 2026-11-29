Board photos. One photo per board, named <board-slug>.svg (a JPEG packed in an SVG, because the update tool can only push text files).
To add or swap a photo: put the new picture in the photos-in folder, add or edit its line in tools/photo-map.json (board slug, credit, optional crop), then run tools/photo_import.py and tools/build_site.py.
The importer removes location data (EXIF), fixes rotation, resizes for phones and writes the full image and a small thumbnail (thumbs/<slug>.svg).
Set "credit" to null for Mark's own photos. Any other value is shown on the board page as "Image: <credit>". Photos taken from Google Maps are credited "Image: Google Maps".
On the site itself, a real objects/photos/<slug>.jpg dropped next to these files is shown first on that board's page.
