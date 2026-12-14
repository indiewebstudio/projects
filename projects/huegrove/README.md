# Huegrove

Huegrove is a color workspace with curated palettes, a harmony-based generator and focused color tools. It lets you preview combinations in example layouts, keep local favorites and export colors for code or design workflows.

[Official website](https://huegrove.com/) · [Product directory](../../README.md)

Reviewed 2026-12-14 from local source. **Live deployment and end-to-end operation have not been verified.**

## Build a palette in context

Start from a curated palette or choose a harmony in the generator. Lock a useful color and generate alternatives around it. Compare the example layouts to see the balance between background, text and accents, then inspect the actual pairs you intend to use.

Use the export section for the target format. Role-based names and numbered colors are different ways to organize the same values; choose names that remain understandable in your own project.

## From an image to a usable interface color

Open Image to Palette, select a photo and inspect the extracted colors. Use the picker to refine an individual value or the shade tool to build a scale. Finally check intended foreground/background combinations with the contrast tool. The dominant color in a photo is not automatically a suitable text or background color.

## Color workflow questions

**Does a palette passing one contrast check make my site accessible?** No. Check the actual pairs, text sizes and states; accessibility includes more than color contrast.

**Where are my favorites?** In browser storage on the current device/profile. Clearing site data removes them.

**Can I share a generator link?** The generator encodes selected colors in the URL, so the recipient can see and reopen those colors.

## Capabilities in the reviewed source

- Browse curated palette pages and save favorites locally.
- Generate harmony-based combinations, lock selected colors and share a color-bearing URL.
- Preview palettes on example landing-page, dashboard, mobile-app and brand layouts.
- Convert color values, build shade scales, extract image colors and check text/background contrast.
- Copy or download color code in multiple languages and token representations.

## Tool directory

These URLs are defined by the reviewed source; they have not been HTTP checked. Entries describe implemented pages, not a guarantee of deployed availability.

### Palette creation

| Tool | Purpose |
| --- | --- |
| [Color Palette Generator](https://huegrove.com/generate/) | Generate harmonious color palettes and see them instantly on a website, dashboard, mobile app and brand board. Lock, edit, add or remove colors, then copy or share. |

### Color utilities

| Tool | Purpose |
| --- | --- |
| [Color Picker](https://huegrove.com/tools/color-picker/) | Pick a color and convert it between HEX, RGB, HSL and HSV. Copy any format, see its complement and lighter or darker variations. |
| [Contrast Checker](https://huegrove.com/tools/contrast-checker/) | Check the contrast ratio between text and background colors against WCAG AA and AAA, with suggested accessible alternatives. |
| [Color Shades](https://huegrove.com/tools/color-shades/) | Generate a consistent 50–950 scale of tints and shades from any color, then copy it as HEX, CSS variables or JSON. |
| [Image to Palette](https://huegrove.com/tools/image-to-palette/) | Extract a palette of dominant colors from any image. Processing happens in your browser; images are never uploaded. |

## Access and data processing

The reviewed tools are free and account-free. Export choices vary by page; the product-level format list is not a promise that every tool exports every listed format.

Color manipulation and image extraction run in browser code. Favorites use local storage, and palette data is loaded from the same site. Shared URLs can expose the selected colors. The privacy text mentions ordinary server logs; deployed server behavior was not inspected.

## Limitations

- A contrast result for one pair does not establish accessibility of an entire layout.
- A generated harmony or assigned preview role does not guarantee suitable use for every text size or UI state.
- Local favorites are not an account-synced collection.
- Photo palette results depend on the input image and extraction method.

## Official references

- [Official website](https://huegrove.com/)
- [Palette collection](https://huegrove.com/palettes/)
- [Color tools](https://huegrove.com/tools/)
- [Generator](https://huegrove.com/generate/)
- [Privacy](https://huegrove.com/privacy/)

## Review evidence

- Repository `huegrove`, revision `a3ced9f683949f8003ac676c6c31ba1c4c186401`: `public/tools/index.html`, `public/generate/index.html`, `public/app.js`, `public/tools.js`, `public/color.js`, `public/privacy/index.html`.

The current color utilities and export code were used rather than older palette-count notes. No fixed collection size is promised and no palette dataset or product art is copied into this repository.
