# torsnap (Python)

A lightweight Python CLI tool for capturing full-page screenshots of `.onion` sites over Tor, complete with UTC timestamps and SHA-256 file hashes for forensic integrity and archiving.

## Features

- Routes headless Chromium traffic through a local Tor SOCKS5 proxy.
- Captures full-page PNG screenshots of target `.onion` URLs.
- Generates a companion JSON metadata file containing the target URL, RFC3339 UTC timestamp, filename, and SHA-256 hash.
- Configurable via CLI flags for proxy, output directory, and timeouts.

## Prerequisites

- **Python** 3.10+
- **Tor** service running locally (default SOCKS5 port `9050`)

### Starting Tor

- **Linux (systemd):** `sudo systemctl start tor`
- **macOS (Homebrew):** `brew services start tor`
- **Docker:** `docker run -d --name tor -p 127.0.0.1:9050:9050 dperson/torproxy`

## Installation

```bash
git clone https://github.com/codacube/torsnap-py.git
cd torsnap-py
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install playwright
playwright install chromium
```
