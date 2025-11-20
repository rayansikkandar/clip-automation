#!/usr/bin/env python3
"""
Rename clips to sequential format (clip_001, clip_002, etc.)
"""

import argparse
from pathlib import Path


def rename_sequential(clips_dir: str, prefix: str = "clip", start_num: int = 1, dry_run: bool = False):
    """
    Rename all clips sequentially

    Args:
        clips_dir: Directory containing clips
        prefix: Prefix for renamed files
        start_num: Starting number
        dry_run: If True, only show what would be renamed
    """

    # Find all video files
    video_files = []
    for ext in ['.mp4', '.avi', '.mov', '.mkv', '.webm']:
        video_files.extend(Path(clips_dir).glob(f"*{ext}"))

    # Sort by name
    video_files = sorted(video_files)

    if not video_files:
        print(f"❌ No video files found in {clips_dir}")
        return

    print("=" * 70)
    print(f"{'DRY RUN - ' if dry_run else ''}RENAMING CLIPS")
    print("=" * 70)
    print(f"Found {len(video_files)} video files\n")

    counter = start_num
    renamed = 0

    for old_path in video_files:
        # Get extension
        ext = old_path.suffix

        # Generate new name
        new_name = f"{prefix}_{counter:03d}{ext}"
        new_path = old_path.parent / new_name

        # Skip if already has the target name
        if old_path.name == new_name:
            print(f"⏭️  {old_path.name} (already correct)")
            counter += 1
            continue

        # Check if target exists
        if new_path.exists():
            print(f"⚠️  {old_path.name} → {new_name} (target exists, skipping)")
            counter += 1
            continue

        print(f"{'[DRY RUN] ' if dry_run else ''}✅ {old_path.name} → {new_name}")

        if not dry_run:
            old_path.rename(new_path)
            renamed += 1

        counter += 1

    print("\n" + "=" * 70)
    if dry_run:
        print(f"DRY RUN COMPLETE")
        print(f"Would rename {counter - start_num} files")
    else:
        print(f"✅ COMPLETE: Renamed {renamed} files")
        print(f"📁 Location: {clips_dir}/")
    print("=" * 70)


def main():
    parser = argparse.ArgumentParser(
        description="Rename clips to sequential format",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Rename clips in directory
  python rename_sequential.py output/clips/

  # Custom prefix
  python rename_sequential.py output/clips/ --prefix video

  # Start from different number
  python rename_sequential.py output/clips/ --start 100

  # Dry run (show what would be renamed)
  python rename_sequential.py output/clips/ --dry-run
        """
    )

    parser.add_argument("clips_dir", help="Directory containing clips to rename")
    parser.add_argument("--prefix", default="clip", help="Prefix for renamed files")
    parser.add_argument("--start", type=int, default=1, help="Starting number")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be renamed without actually renaming")

    args = parser.parse_args()

    rename_sequential(args.clips_dir, args.prefix, args.start, args.dry_run)


if __name__ == "__main__":
    main()
