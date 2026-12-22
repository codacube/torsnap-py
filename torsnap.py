import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from playwright.sync_api import sync_playwright


def parse_args():
    parser = argparse.ArgumentParser(
        description="Capture full-page screenshots of .onion sites over Tor with UTC timestamps and SHA-256 hashes."
    )
    parser.add_argument(
        "-u", "--url",
        required=True,
        help="Target .onion URL (e.g., http://example.onion)",
    )
    parser.add_argument(
        "-p", "--proxy",
        default="socks5://127.0.0.1:9050",
        help="Tor SOCKS5 proxy address (default: socks5://127.0.0.1:9050)",
    )
    parser.add_argument(
        "-o", "--out",
        default=".",
        help="Output directory for screenshots and metadata (default: current directory)",
    )
    parser.add_argument(
        "-t", "--timeout",
        type=int,
        default=60,
        help="Page load timeout in seconds (default: 60)",
    )
    parser.add_argument(
        "-w", "--wait",
        type=int,
        default=5,
        help="Extra wait time in seconds after page load for dynamic content (default: 5)",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            proxy={"server": args.proxy},
        )
        page = browser.new_page()
        page.goto(args.url, wait_until="networkidle", timeout=args.timeout * 1000)
        page.wait_for_timeout(args.wait * 1000)

        img_bytes = page.screenshot(full_page=True)
        browser.close()

    now = datetime.now(timezone.utc)
    file_timestamp = now.strftime("%Y%m%d_%H%M%SZ")
    iso_timestamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    sha256_hash = hashlib.sha256(img_bytes).hexdigest()

    img_filename = f"capture_{file_timestamp}.png"
    img_path = out_dir / img_filename
    img_path.write_bytes(img_bytes)

    metadata = {
        "url": args.url,
        "timestamp_utc": iso_timestamp,
        "filename": img_filename,
        "sha256": sha256_hash,
    }

    meta_path = out_dir / f"capture_{file_timestamp}.json"
    meta_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    print(f"Saved: {img_path}\nTimestamp: {iso_timestamp}\nSHA-256: {sha256_hash}")


if __name__ == "__main__":
    main()