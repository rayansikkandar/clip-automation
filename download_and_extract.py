#!/usr/bin/env python3
"""
Video Dataset Builder - Download & Extract Tool
Downloads YouTube videos and extracts 30-second training clips
"""

import yt_dlp
import cv2
import os
import subprocess
from pathlib import Path
import argparse
from typing import List
import sys


def download_videos(urls: List[str], output_dir: str = "output/downloads") -> List[str]:
    """
    Download videos from YouTube URLs

    Args:
        urls: List of YouTube URLs
        output_dir: Where to save downloads

    Returns:
        List of downloaded file paths
    """

    Path(output_dir).mkdir(parents=True, exist_ok=True)

    print("=" * 70)
    print("STEP 1: DOWNLOADING VIDEOS")
    print("=" * 70)

    ydl_opts = {
        'format': 'best[height<=1080]',
        'outtmpl': f'{output_dir}/%(title)s.%(ext)s',
        'quiet': True,
        'no_warnings': True,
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

                print(f"   ✅ {title}")
                print(f"   Duration: {duration}s")
            except Exception as e:
                print(f"   ❌ Failed: {e}")

    print(f"\n✅ Downloaded {len(downloaded)}/{len(urls)} videos")
    return downloaded


def extract_clips(video_path: str, output_dir: str, clip_duration: int = 30) -> int:
    """
    Extract fixed-length clips from a video

    Args:
        video_path: Path to source video
        output_dir: Where to save clips
        clip_duration: Clip length in seconds

    Returns:
        Number of clips extracted
    """

    # Get video info
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = total_frames / fps if fps > 0 else 0
    cap.release()

    if duration < clip_duration:
        print(f"   ⚠️  Too short ({duration:.1f}s), skipping")
        return 0

    # Calculate number of clips
    num_clips = int(duration / clip_duration)

    # Extract clips
    clips_extracted = 0
    for i in range(num_clips):
        start_time = i * clip_duration

        # Generate temp filename
        temp_output = f"{output_dir}/temp_{os.getpid()}_{clips_extracted:03d}.mp4"

        # FFmpeg command
        cmd = [
            'ffmpeg',
            '-i', video_path,
            '-ss', str(start_time),
            '-t', str(clip_duration),
            '-c', 'copy',
            '-y', temp_output,
            '-loglevel', 'error'
        ]

        result = subprocess.run(cmd, capture_output=True)

        if result.returncode == 0:
            clips_extracted += 1
        else:
            print(f"   ⚠️  Failed to extract clip at {start_time}s")

    return clips_extracted


def rename_sequential(clips_dir: str, start_num: int = 1):
    """
    Rename all clips sequentially

    Args:
        clips_dir: Directory containing clips
        start_num: Starting number
    """

    # Find all temp clips
    temp_clips = sorted(Path(clips_dir).glob("temp_*.mp4"))

    counter = start_num
    for temp_path in temp_clips:
        new_path = Path(clips_dir) / f"clip_{counter:03d}.mp4"
        temp_path.rename(new_path)
        counter += 1


def verify_clips(clips_dir: str) -> dict:
    """
    Verify all clips are valid

    Returns:
        Dictionary with verification results
    """

    clips = sorted(Path(clips_dir).glob("clip_*.mp4"))

    results = {
        'total': len(clips),
        'valid': 0,
        'invalid': [],
        'warnings': []
    }

    for clip in clips:
        cap = cv2.VideoCapture(str(clip))

        if not cap.isOpened():
            results['invalid'].append(str(clip.name))
            continue

        fps = cap.get(cv2.CAP_PROP_FPS)
        frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        duration = frames / fps if fps > 0 else 0

        cap.release()

        # Check quality
        if duration < 10:
            results['warnings'].append(f"{clip.name}: Too short ({duration:.1f}s)")
        elif width < 640 or height < 480:
            results['warnings'].append(f"{clip.name}: Low resolution ({width}x{height})")
        else:
            results['valid'] += 1

    return results


def main():
    parser = argparse.ArgumentParser(
        description="Download YouTube videos and extract training clips",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # From URL file
  python download_and_extract.py -f youtube_urls.txt

  # Single URL
  python download_and_extract.py -u "https://youtube.com/watch?v=..."

  # Multiple URLs
  python download_and_extract.py -u URL1 -u URL2 -u URL3

  # Custom clip duration (45 seconds)
  python download_and_extract.py -f urls.txt -d 45

  # Keep source videos
  python download_and_extract.py -f urls.txt --keep-source
        """
    )

    parser.add_argument("-f", "--file", help="Text file with URLs (one per line)")
    parser.add_argument("-u", "--url", action="append", help="YouTube URL (can specify multiple)")
    parser.add_argument("-d", "--duration", type=int, default=30, help="Clip duration (seconds)")
    parser.add_argument("-o", "--output", default="output/clips", help="Output directory for clips")
    parser.add_argument("--keep-source", action="store_true", help="Keep downloaded source videos")

    args = parser.parse_args()

    # Collect URLs
    urls = []

    if args.file:
        if not os.path.exists(args.file):
            print(f"❌ Error: File not found: {args.file}")
            return

        with open(args.file) as f:
            urls.extend([line.strip() for line in f if line.strip() and not line.startswith('#')])

    if args.url:
        urls.extend(args.url)

    if not urls:
        print("❌ Error: No URLs provided")
        print("\nProvide URLs via:")
        print("  -f youtube_urls.txt    (file with URLs)")
        print("  -u URL                 (command line)")
        parser.print_help()
        return

    print(f"\n📊 Processing {len(urls)} video(s)")
    print(f"⏱️  Clip duration: {args.duration} seconds")
    print(f"📁 Output: {args.output}/\n")

    # Step 1: Download
    downloads_dir = "output/downloads"
    downloaded = download_videos(urls, downloads_dir)

    if not downloaded:
        print("\n❌ No videos downloaded successfully")
        return

    # Step 2: Extract clips
    print("\n" + "=" * 70)
    print("STEP 2: EXTRACTING CLIPS")
    print("=" * 70)

    Path(args.output).mkdir(parents=True, exist_ok=True)

    total_clips = 0

    for i, video in enumerate(downloaded, 1):
        print(f"\n[{i}/{len(downloaded)}] {Path(video).name}")
        print(f"   Extracting {args.duration}s clips...")

        clips = extract_clips(video, args.output, args.duration)
        total_clips += clips

        print(f"   ✅ Extracted {clips} clips")

    # Step 3: Rename sequentially
    print("\n" + "=" * 70)
    print("STEP 3: ORGANIZING CLIPS")
    print("=" * 70)

    rename_sequential(args.output)
    print(f"✅ Renamed all clips sequentially")

    # Step 4: Verify
    print("\n" + "=" * 70)
    print("STEP 4: VERIFYING CLIPS")
    print("=" * 70)

    results = verify_clips(args.output)

    print(f"\n📊 Verification Results:")
    print(f"   Total clips: {results['total']}")
    print(f"   Valid clips: {results['valid']}")

    if results['invalid']:
        print(f"   ❌ Invalid: {len(results['invalid'])}")
        for clip in results['invalid']:
            print(f"      - {clip}")

    if results['warnings']:
        print(f"   ⚠️  Warnings: {len(results['warnings'])}")
        for warning in results['warnings'][:5]:  # Show first 5
            print(f"      - {warning}")

    # Step 5: Cleanup
    if not args.keep_source:
        print("\n" + "=" * 70)
        print("STEP 5: CLEANUP")
        print("=" * 70)

        import shutil
        shutil.rmtree(downloads_dir)
        print(f"✅ Removed source videos from {downloads_dir}/")

    # Final summary
    print("\n" + "=" * 70)
    print("✅ COMPLETE!")
    print("=" * 70)
    print(f"📁 Location: {args.output}/")
    print(f"📊 Total clips: {results['valid']}")
    print(f"\nReady for labeling! 🚀")


if __name__ == "__main__":
    main()
