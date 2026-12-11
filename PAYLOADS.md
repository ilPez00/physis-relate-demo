# Pinned payloads — provenance

The demo world replays two captured external payloads (no network needed at
replay time). These are public data feeds, captured on 2026-11-19 and pinned
by sha256 upstream; the capture itself is a recorded artifact, not an engine
measurement.

| Payload | Source URL (as fetched) | sha256 |
|---|---|---|
| `usgs-sicily-m2-since-2026-11-01.geojson` | `https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&starttime=2026-11-01&minmagnitude=2&minlatitude=37.5&maxlatitude=39&minlongitude=13&maxlongitude=16` | `78ec3fa2f317a9ce5d2d537811e1165adb85c5f41595633da3fd58b8da4ce83d` |
| `open-meteo-38.22-15.24.json` | `https://api.open-meteo.com/v1/forecast?latitude=38.22&longitude=15.24` (current-weather archive shape, captured 2026-11-19) | `c6d9f68bb1c6fbfeafe144642c270077ca7cd1daf81ebc73bb40716e4bf426bd` |

The payload files themselves are not committed here: the committed
`world.cypher` is the deterministic export of the world they helped
establish, and re-fetching them is not required to run the demo. The
hashes above are recorded at capture time; the upstream harness that pins
payloads by hash before replay is public —
[`demos/world-demo.sh`](https://github.com/ilPez00/physis-engine/blob/main/demos/world-demo.sh)
in [ilPez00/physis-engine](https://github.com/ilPez00/physis-engine).
