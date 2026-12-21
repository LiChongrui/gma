# Example scripts

Every card of the site gallery (`docs/Example/`) is produced by one script here.

- `python examples/<name>.py` — redraw one figure into `examples/figures/`.
- `python examples/make_thumbs.py` — pad every figure into a 1200 x 840 sheet and
  write the cards to `.vuepress/public/example/`.

The scripts only use `gma` and `matplotlib`, so they double as the code shown on
the example pages. Keep them runnable one by one, no shared state.

| Script | Page |
| --- | --- |
| `china_overview.py` | `docs/Example/china_overview.md` |
| `world_layers.py` | `docs/Example/world_layers.md` |
| `compass_catalog.py` | `docs/Example/compass_catalog.md` |
| `scalebar_catalog.py` | `docs/Example/scalebar_catalog.md` |
| `marker_catalog.py` | `docs/Example/marker_catalog.md` |
