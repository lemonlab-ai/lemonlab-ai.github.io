# LemonLab

Japanese-language cultural essays and a comparison of 21 instances of 無. The homepage uses relative URLs and no analytics. Open index.html locally or serve the repository root as a static site.

The 42 crops in ink/ are from the [Cleveland Museum of Art, 1963.102](https://www.clevelandart.org/art/1963.102), CC0, via Sanpitsu. The essays remain on note.

The reader in sanpitsu/ is the standalone output of [Sanpitsu-AI at d5363d3](https://github.com/lemonlab-ai/Sanpitsu-AI/tree/d5363d3eb8dfe532c03153e9c8722c3f6f8f70f8). Run python build.py there to rebuild. The reader code uses AGPL-3.0. Derived glyphs retain the Arphic Public License embedded in the reader. See [sources and notices](https://github.com/lemonlab-ai/Sanpitsu-AI/tree/d5363d3eb8dfe532c03153e9c8722c3f6f8f70f8/assets/wen).

## Development

No build step. Serve the root with `python3 -m http.server 8000` and run `python3 scripts/check_site.py` before opening a pull request. GitHub Pages publishes `main`, so changes go through a branch and a pull request.

See [AGENTS.md](AGENTS.md), [HANDOFF.md](HANDOFF.md) and the [Cloudflare Pages migration notes](docs/cloudflare-migration.md).
