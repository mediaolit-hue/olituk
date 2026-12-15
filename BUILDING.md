# Building the static site

Olit's HTML pages are the page templates; the JSON files supply the feeds and story data, and the `images/` directory plus local video files supply the assets. The standard-library Python builder copies these into a complete static site:

```sh
python3 build_site.py
```

By default, the generated site is written to `dist/`. To build elsewhere:

```sh
python3 build_site.py --output /path/to/olit-site
```

The builder validates JSON data and `sitemap.xml` before copying. It does not change GitHub Pages settings or publish the generated files; the current live-site workflow remains unchanged.
