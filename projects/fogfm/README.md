# Fog FM

Fog FM is an online electronic radio product designed for continuous atmospheric listening. Its source includes a live HLS player, current and recent track information, a searchable track catalog, favorites and a fullscreen Fog TV presentation.

[Official website](https://fogfm.com/) · [Product directory](../../README.md)

Reviewed 2026-12-14 from local source. **Live deployment and end-to-end operation have not been verified.**

## Start listening

Open the live player and press Play; browsers commonly require a user gesture before audio starts. The listening guide provides an HLS stream address for compatible players such as VLC. Use Fog TV if you want a fuller visual presentation on a separate screen.

A supported player and a reachable stream are both necessary. This source review did not play or record the station.

## Identify music and understand the offering

Use recent-track information or search the catalog when a selection interests you. Favorites belong to the current browser and are not an account library. The source FAQ describes a mix that can include AI-generated music and original compositions; no claim about the provenance of each individual recording is made by this directory.

## Listening questions

**Can I download or reuse the music in a video?** The checked-in terms do not grant redistribution or rebroadcast rights. Ask the product through its official contact channel.

**Why might the audio stop on a phone?** Network conditions and device background-audio restrictions can interrupt playback. The listening guide offers device-specific suggestions, but compatibility was not tested here.

## Capabilities in the reviewed source

- Browser playback of a station HLS stream.
- Now-playing, upcoming and recent track displays.
- Track catalog and favorites stored in the browser.
- Fog TV visuals and instructions for compatible external players.

## Tool directory

These URLs are defined by the reviewed source; they have not been HTTP checked. Entries describe implemented pages, not a guarantee of deployed availability.

### Listening and atmosphere

| Tool | Purpose |
| --- | --- |
| [Live radio player](https://fogfm.com/) | Start the station stream, control volume and inspect current or recent track information. |
| [Track catalog](https://fogfm.com/tracks.html) | Browse and search the station catalog and keep browser-local favorites. |
| [Fog TV](https://fogfm.com/tv.html) | Open a fullscreen presentation with station visuals, a clock and track information. |
| [Places](https://fogfm.com/places.html) | Explore the station's atmospheric place pages. |
| [Wallpapers](https://fogfm.com/wallpapers.html) | Browse station wallpapers for personal device use. |

## Access and data processing

The checked-in site describes free personal listening without accounts, ads or presenters. This records the editorial offering and implemented player, not measured 24/7 availability. Public/commercial playback and redistribution are not covered by personal listening access.

Radio playback connects to streaming infrastructure; it is not local-only processing. The privacy text describes technical connection information and Cloudflare aggregate analytics. Favorites use browser storage. Deployed logs and analytics settings were not audited.

## Limitations

- Playback and catalog APIs require working network and streaming infrastructure.
- Mobile background playback depends on browser and battery restrictions.
- Track metadata and audio may be offset because they are delivered separately.
- The source README includes ideas for additional mood channels; those are not listed as available stations.
- Music, stream reuse and public/commercial playback require the permissions described in the product terms; no audio is redistributed here.

## Official references

- [Official website](https://fogfm.com/)
- [Listening guide](https://fogfm.com/listen.html)
- [FAQ](https://fogfm.com/faq.html)
- [Music information](https://fogfm.com/music.html)
- [Privacy](https://fogfm.com/privacy.html)
- [Terms](https://fogfm.com/terms.html)

## Review evidence

- Repository `fogfm.com`, revision `baf03ea72de425186951f4701bce7f37c8d7377a`: `public/index.html`, `public/listen.html`, `public/faq.html`, `public/privacy.html`, `public/terms.html`, `main.go`, `public/assets/catalog.js`, `public/assets/favorites.js`.

The current web player, catalog/favorites scripts and Go HLS/API implementation were reviewed. Future channel ideas in the repository README are not counted as released streams. No music files are copied.
