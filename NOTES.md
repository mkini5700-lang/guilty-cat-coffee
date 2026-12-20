# Notes

Entry for make.fun bounty "Caught Red-Handed: The Guilty Cat"
(`u-vinzsenzo-caught-red-handed-the-guilty-cat-c8f68b0d`).

- Final image: `entry.png`, 1024×1024 PNG, under 1 MiB, wordless (no text,
  letters, or logo; plain teal mug).
- Scene: a plump grey 3D-animated cat beside a freshly knocked-over coffee
  mug, doing an exaggerated innocent shrug with side-glancing guilty eyes
  and a forced grin, while the coffee puddle and paw-print trail incriminate
  it. The shrug pose was chosen over paw-on-mug "caught in the act" variants
  because it tells the pretending-innocence half of the story, not just the
  spill.
- Eight variants were generated and blind-judged; see `VARIANTS.md` for
  prompts, scores, and the winner iteration. Variant images are not in this
  repository.
- The winning render was converted from WebP to PNG with Pillow
  (libimagequant 256-colour palette) to fit the 1 MiB gate without visible
  quality loss; the converted file was visually re-checked.
- `main.py` (stdlib only) validates the PNG signature, IHDR dimensions, and
  size, then atomically copies `entry.png` to `$OUTPUT_DIR` /
  `$MAKEFUN_OUTPUT_DIR` / `/output` with mode 0644.
