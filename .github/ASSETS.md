# Profile Assets

The README uses local, self-contained SVGs. No third-party statistics or image-generation endpoint is required at runtime.

## Rebuild

```sh
npm ci
python -m pip install -r requirements.txt
npm run assets
npm run header
npm run check
```

The header uses licensed Golos Text glyph outlines and Lucide icons. Text remains available through the image description and the SVG title/description. Edit the copy in `scripts/build-header-svg.py` to regenerate the artwork.

`picture` selects the compact layout at GitHub's medium breakpoint. Separate static SVGs respect the visitor's reduced-motion preference. Theme colors are resolved inside each SVG: combining theme and size conditions in a README source can be rewritten by GitHub's `themed-picture` element.

All production images are in `assets/`; intermediate files and local QA output are ignored. Original banner files and the existing contribution workflow are not used by the redesigned README and have been left untouched.
