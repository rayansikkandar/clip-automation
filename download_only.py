#!/usr/bin/env python3
"""
Download YouTube videos only (no extraction)
"""

import yt_dlp
import argparse
from pathlib import Path
from typing import List


def download_videos(urls: List[str], output_dir: str = "output/downloads") -> List[str]:
    """Download videos from YouTube URLs"""

    Path(output_dir).mkdir(parents=True, exist_ok=True)

    print("=" * 70)
    print("DOWNLOADING VIDEOS")
    print("=" * 70)

    ydl_opts = {
        'format': 'best[height<=1080]',
        'outtmpl': f'{output_dir}/%(title)s.%(ext)s',
        'quiet': False,
        'no_warnings': False,
    }

    downloaded = []

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{len(urls)}] {url}")
            try:
                info = ydl.extract_info(url, download=True)
                filepath = ydl.prepare_filename(info)
                downloaded.append(filepath)

                # Get video info
                duration = info.get('duration', 0)
                title = info.get('title', 'Unknown')

                print(f"✅ {title}")
                print(f"   Duration: {duration}s")
                print(f"   Saved to: {filepath}")
            except Exception as e:
                print(f"❌ Failed: {e}")

    print(f"\n{'=' * 70}")
    print(f"✅ Downloaded {len(downloaded)}/{len(urls)} videos")
    print(f"📁 Location: {output_dir}/")
    print(f"{'=' * 70}")

    return downloaded


def main():
    parser = argparse.ArgumentParser(
        description="Download YouTube videos (no extraction)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # From URL file
  python download_only.py -f youtube_urls.txt

  # Single URL
  python download_only.py -u "https://youtube.com/watch?v=..."

  # Multiple URLs
  python download_only.py -u URL1 -u URL2

  # Custom output directory
  python download_only.py -f urls.txt -o my_videos/
        """
    )

    parser.add_argument("-f", "--file", help="Text file with URLs (one per line)")
    parser.add_argument("-u", "--url", action="append", help="YouTube URL (can specify multiple)")
    parser.add_argument("-o", "--output", default="output/downloads", help="Output directory")

    args = parser.parse_args()

    # Collect URLs
    urls = []

    if args.file:
        with open(args.file) as f:
            urls.extend([line.strip() for line in f if line.strip() and not line.startswith('#')])

    if args.url:
        urls.extend(args.url)

    if not urls:
        print("❌ Error: No URLs provided")
        parser.print_help()
        return

    print(f"\n📊 Processing {len(urls)} video(s)")
    print(f"📁 Output: {args.output}/\n")

    download_videos(urls, args.output)


if __name__ == "__main__":
    main()
