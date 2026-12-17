# Deco Drop

A falling-block puzzle game built from Adama Studio's Deco collection plates.

Every piece is made of real product photos: semicircle plates (2 squares) and quarter plates (1 square), all in one random color per piece. When a row clears through a standing semicircle, the half that's left turns into the matching quarter plate. Cleared rows play a synthesized ceramic-shatter sound that grows with the number of rows. In the background, a MIDI-style Korobeiniki plays on synthesized ceramic tiles (melody, bouncing-octave bass and tile-clack percussion; long notes are rolled like a marimba) and speeds up with each level. Pieces fall faster with each level, following the classic guideline speed curve.

**Play:** open `index.html` in a browser. It's one self-contained file, with the plate photos embedded.

**Controls:** ← → move · ↓ soft drop · ↑ / X rotate · Z rotate back · Space hard drop · C hold · P pause · N music on/off · M sound effects on/off. On phones: swipe to move, tap to rotate, swipe down to drop.

## Files

- `index.html`: the built game.
- `src/template.html`: game code, with a `/*PLATES*/` placeholder for the images.
- `src/plates.json`: the cut-out plate photos (WebP, base64), 13 colors × semicircle + quarter.
- `src/build.py`: rebuilds `index.html` from the two files above (`python3 src/build.py`).
- `src/cut_plates.py`: how the plates were cut from the product photos (needs Pillow and NumPy).
