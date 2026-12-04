# Architecture
- web/: dependency-free responsive browser UI.
- backend/: optional Python JSON API using the standard library.
- native/: separate C++ command-line sample.
- android/: Kotlin starter with Leanback launcher intent support.
- api/: OpenAPI contract.
- playlists/: intentionally non-functional M3U template.
The browser prototype stores the watchlist in localStorage. It does not connect to paid provider accounts or play protected content. Provider tiles open official websites.
