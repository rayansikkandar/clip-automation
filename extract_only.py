#!/usr/bin/env python3
"""
Extract clips from already-downloaded videos
"""

import cv2
import subprocess
import argparse
from pathlib import Path
import os


def extract_clips(video_path: str, output_dir: str, clip_duration: int = 30) -> int:
    """Extract fixed-length clips from a video"""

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
    """Rename all clips sequentially"""

    # Find all temp clips
    temp_clips = sorted(Path(clips_dir).glob("temp_*.mp4"))

    counter = start_num
    for temp_path in temp_clips:
        new_path = Path(clips_dir) / f"clip_{counter:03d}.mp4"
        temp_path.rename(new_path)
        counter += 1


def main():
    parser = argparse.ArgumentParser(
        description="Extract clips from downloaded videos",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Extract from downloads directory
  python extract_only.py -i output/downloads/

  # Custom clip duration (45 seconds)
  python extract_only.py -i output/downloads/ -d 45

  # Custom output directory
  python extract_only.py -i videos/ -o my_clips/
        """
    )

    parser.add_argument("-i", "--input", required=True, help="Input directory with videos")
    parser.add_argument("-o", "--output", default="output/clips", help="Output directory for clips")
    parser.add_argument("-d", "--duration", type=int, default=30, help="Clip duration (seconds)")

    args = parser.parse_args()

    # Find all video files
    input_path = Path(args.input)
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.webm', '.flv']
    videos = []

    for ext in video_extensions:
        videos.extend(input_path.glob(f"*{ext}"))

    if not videos:
        print(f"❌ No videos found in {args.input}")
        return

    print(f"\n📊 Found {len(videos)} video(s)")
    print(f"⏱️  Clip duration: {args.duration} seconds")
    print(f"📁 Output: {args.output}/\n")

    # Extract clips
    print("=" * 70)
    print("EXTRACTING CLIPS")
    print("=" * 70)

    Path(args.output).mkdir(parents=True, exist_ok=True)

    total_clips = 0

    for i, video in enumerate(videos, 1):
        print(f"\n[{i}/{len(videos)}] {video.name}")
        print(f"   Extracting {args.duration}s clips...")

        clips = extract_clips(str(video), args.output, args.duration)
        total_clips += clips

        print(f"   ✅ Extracted {clips} clips")

    # Rename sequentially
    print("\n" + "=" * 70)
    print("ORGANIZING CLIPS")
    print("=" * 70)

    rename_sequential(args.output)
    print(f"✅ Renamed all clips sequentially")

    # Final summary
    print("\n" + "=" * 70)
    print("✅ COMPLETE!")
    print("=" * 70)
    print(f"📁 Location: {args.output}/")
    print(f"📊 Total clips: {total_clips}")


if __name__ == "__main__":
    main()
