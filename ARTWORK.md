# Bundled character artwork

KiriFetch bundles five existing character illustrations as local transparent PNGs in `app/src/main/res/drawable-nodpi/`. No AI-generated artwork, generative editing, reconstruction, or AI upscaling was used.

## Current selections

- **Kirino Kousaka** — owner-selected transparent PNG from [PNGWing](https://www.pngwing.com/en/free-png-kegmm-). The supplied 850 × 1300 PNG already has alpha; processing only trims transparent margins and proportionally fits it to the app's shared portrait canvas.
- **Kuroneko (Ruri Gokou)** — owner-selected transparent PNG from [PNGWing](https://www.pngwing.com/en/free-png-xqptv-). The supplied 1024 × 1462 PNG already has alpha; processing only trims transparent margins and proportionally fits it to the app's shared portrait canvas. Its long hair remains intact.
- **Saori Makishima** — owner-selected 650 × 920 opaque image from [Pixiv artwork 41951056](https://www.pixiv.net/en/artworks/41951056#1). Conventional OpenCV GrabCut with a hand-traced silhouette, connected background-color cleanup, and light edge feathering removes the room background. Glasses, raised hand, hair, clothing, and the original crop are retained.
- **Ayase Aragaki** — the existing approved transparent figure isolated from the official [Oreimo character profile](https://www.oreimo-anime.com/chara/ch05.html). This task did not alter the asset.
- **Shiro** — the existing approved transparent figure hosted by the [No Game No Life Wiki](https://de.no-game-no-life.wikia.com/wiki/Shiro). This task did not alter the asset.

## Provenance and processing

The three new owner-supplied files remain unchanged under `owner_art_selections/` and are also archived as `owner-kirino.png`, `owner-kuroneko.png`, and `owner-saori.png` in `.artwork/source-illustrations/`. The user-provided source URLs are recorded in `owner_art_selections/origins.txt`. `.artwork/process_owner_selections.py` documents the reproducible processing used for this selection update. Only the two already-transparent PNGs are proportionally resized and placed on the common canvas; only Saori receives background removal.

The source pages and user-provided files do not establish redistribution rights for KiriFetch. Copyright remains with the respective artists and rights holders; this provenance record is not a license or endorsement. Treat reuse or redistribution as requiring separate rights clearance.
