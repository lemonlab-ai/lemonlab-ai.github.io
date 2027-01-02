# LemonLab

Japanese-language cultural essays and a comparison of 21 instances of 無. The homepage uses relative URLs and no analytics. Open index.html locally or serve the repository root as a static site.

The 42 crops in ink/ are from the [Cleveland Museum of Art, 1963.102](https://www.clevelandart.org/art/1963.102), CC0, via Sanpitsu. The essays remain on note.

The reader in sanpitsu/ is the standalone output of [Sanpitsu-AI at d5363d3](https://github.com/lemonlab-ai/Sanpitsu-AI/tree/d5363d3eb8dfe532c03153e9c8722c3f6f8f70f8). Run python build.py there to rebuild. The reader code uses AGPL-3.0. Derived glyphs retain the Arphic Public License embedded in the reader. See [sources and notices](https://github.com/lemonlab-ai/Sanpitsu-AI/tree/d5363d3eb8dfe532c03153e9c8722c3f6f8f70f8/assets/wen).

## Production

Run `python3 build.py` and publish only `dist/web` to Cloudflare Pages on lemonlab.ai. The build links to sanpitsu.lemonlab.ai and redirects the former /sanpitsu/ route. The legacy GitHub Pages bundle is excluded. Keep mail and other DNS records intact.

For native Cloudflare Git integration, select main and use the build settings above. Alternatively, for Actions direct upload, create the Pages project and configure repository variables CLOUDFLARE_PROJECT and CLOUDFLARE_ACCOUNT_ID plus the Pages edit secret CLOUDFLARE_API_TOKEN. Run the workflow manually or push main. Use one deployment method at a time.
