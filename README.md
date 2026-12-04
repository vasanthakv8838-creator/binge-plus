# Binge+ — TV interface recreation

An independent, open-source starter project inspired by the *experience category* of Tata Play Binge+: a TV-first launcher for discovery, live-TV entry points, and streaming-service shortcuts.

> Unofficial fan-made interface project. Not affiliated with, sponsored by, or endorsed by Tata Play. It does not include Tata Play proprietary software, branding assets, paid content, credentials, or streaming feeds.

## Included prototype

- Responsive TV-style home screen with horizontal content rails.
- Browse, search, category filtering, title details, and a local watchlist.
- Keyboard / remote navigation: arrows move focus, Enter activates, Escape closes dialogs.
- Provider shortcuts open official service websites.
- Live TV demo panel and safe M3U placeholder.
- Python standard-library API for catalogue and health endpoints.
- Separate HTML, CSS, JavaScript, Python, C++, Kotlin, OpenAPI, and M3U files.

Sample titles are fictional. Poster images are remote sample artwork; replace them with assets you own or are licensed to use.

## Project structure

- `web/` — HTML, CSS, JavaScript interface
- `backend/` — Python JSON API
- `native/` — C++ sample utility
- `android/` — Kotlin Android TV starter
- `api/` — OpenAPI contract
- `playlists/` — M3U template (no unauthorised streams)
- `docs/` — architecture and roadmap
- `scripts/` — local run helpers

## Run the web interface

No package installation required:

```bash
cd web
python3 -m http.server 8080
```

Open `http://localhost:8080`.

## Run the Python API

```bash
cd backend
python3 server.py
```

Endpoints:
- `GET /health`
- `GET /api/catalogue`
- `GET /api/categories`

The frontend uses its own local sample catalogue at this stage; the API is a separate starter service.

## C++ sample

```bash
g++ -std=c++17 native/catalogue_cli.cpp -o catalogue_cli
./catalogue_cli
```

## Android starter

Open `android/` in Android Studio with a compatible Android SDK. The Kotlin activity and Leanback launcher intent are a starting point, not a complete Android TV launcher or bootable OS.

## Streaming and legal use

No copyrighted films, TV episodes, paid channel feeds, DRM circumvention, or subscription access are bundled. Provider buttons are website shortcuts only. Add only streams you own or are authorised to use. Never commit API keys, passwords, or subscription credentials.

## Limitations

This is a functional UI prototype, not a copy of Tata Play's private software. Production authentication, payments, cloud sync, EPG, and live playback are not implemented.

## License

MIT. See [LICENSE](LICENSE).
