#!/usr/bin/env python3
"""
Verify clip quality and integrity
"""

import cv2
import argparse
from pathlib import Path


def verify_clips(clips_dir: str, min_duration: int = 10, min_resolution: tuple = (640, 480)) -> dict:
    """
    Verify all clips are valid

    Args:
        clips_dir: Directory containing clips
        min_duration: Minimum duration in seconds
        min_resolution: Minimum resolution (width, height)

    Returns:
        Dictionary with verification results
    """

    clips = sorted(Path(clips_dir).glob("*.mp4"))

    results = {
        'total': len(clips),
        'valid': 0,
        'invalid': [],
        'warnings': [],
        'details': []
    }

    print("=" * 70)
    print("VERIFYING CLIPS")
    print("=" * 70)

    for clip in clips:
        cap = cv2.VideoCapture(str(clip))

        if not cap.isOpened():
            results['invalid'].append(str(clip.name))
            print(f"❌ {clip.name}: Cannot open file")
            continue

        fps = cap.get(cv2.CAP_PROP_FPS)
        frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        duration = frames / fps if fps > 0 else 0

        cap.release()

        # Store details
        details = {
            'name': clip.name,
            'duration': duration,
            'resolution': f"{width}x{height}",
            'fps': fps,
            'frames': frames
        }
        results['details'].append(details)

        # Check quality
        issues = []

        if duration < min_duration:
            issues.append(f"Too short ({duration:.1f}s)")
            results['warnings'].append(f"{clip.name}: Too short ({duration:.1f}s)")

        if width < min_resolution[0] or height < min_resolution[1]:
            issues.append(f"Low resolution ({width}x{height})")
            results['warnings'].append(f"{clip.name}: Low resolution ({width}x{height})")

        if fps < 15:
            issues.append(f"Low FPS ({fps:.1f})")
            results['warnings'].append(f"{clip.name}: Low FPS ({fps:.1f})")

        if issues:
            print(f"⚠️  {clip.name}: {', '.join(issues)}")
        else:
            results['valid'] += 1
            print(f"✅ {clip.name}: {duration:.1f}s, {width}x{height}, {fps:.1f}fps")

    return results


def main():
    parser = argparse.ArgumentParser(
        description="Verify video clip quality",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Verify clips in default directory
  python verify_clips.py output/clips/

  # Custom minimum duration (15 seconds)
  python verify_clips.py output/clips/ --min-duration 15

  # Custom minimum resolution
  python verify_clips.py output/clips/ --min-width 1280 --min-height 720
        """
    )

    parser.add_argument("clips_dir", help="Directory containing clips to verify")
    parser.add_argument("--min-duration", type=int, default=10, help="Minimum duration (seconds)")
    parser.add_argument("--min-width", type=int, default=640, help="Minimum width (pixels)")
    parser.add_argument("--min-height", type=int, default=480, help="Minimum height (pixels)")
    parser.add_argument("--detailed", action="store_true", help="Show detailed stats for all clips")

    args = parser.parse_args()

    results = verify_clips(
        args.clips_dir,
        min_duration=args.min_duration,
        min_resolution=(args.min_width, args.min_height)
    )

    # Print summary
    print("\n" + "=" * 70)
    print("VERIFICATION SUMMARY")
    print("=" * 70)
    print(f"📊 Total clips: {results['total']}")
    print(f"✅ Valid clips: {results['valid']}")

    if results['invalid']:
        print(f"❌ Invalid clips: {len(results['invalid'])}")
        for clip in results['invalid']:
            print(f"   - {clip}")

    if results['warnings']:
        print(f"⚠️  Warnings: {len(results['warnings'])}")
        if len(results['warnings']) > 10:
            print(f"   Showing first 10 of {len(results['warnings'])} warnings:")
            for warning in results['warnings'][:10]:
                print(f"   - {warning}")
        else:
            for warning in results['warnings']:
                print(f"   - {warning}")

    # Detailed stats
    if args.detailed and results['details']:
        print("\n" + "=" * 70)
        print("DETAILED STATISTICS")
        print("=" * 70)

        durations = [d['duration'] for d in results['details']]
        avg_duration = sum(durations) / len(durations)
        min_duration = min(durations)
        max_duration = max(durations)

        print(f"Duration:")
        print(f"   Average: {avg_duration:.1f}s")
        print(f"   Min: {min_duration:.1f}s")
        print(f"   Max: {max_duration:.1f}s")

        resolutions = {}
        for d in results['details']:
            res = d['resolution']
            resolutions[res] = resolutions.get(res, 0) + 1

        print(f"\nResolutions:")
        for res, count in sorted(resolutions.items(), key=lambda x: -x[1]):
            print(f"   {res}: {count} clips")

    # Success/failure
    success_rate = (results['valid'] / results['total'] * 100) if results['total'] > 0 else 0
    print(f"\n{'=' * 70}")
    if success_rate >= 90:
        print(f"✅ SUCCESS: {success_rate:.1f}% clips are valid")
    elif success_rate >= 70:
        print(f"⚠️  WARNING: Only {success_rate:.1f}% clips are valid")
    else:
        print(f"❌ FAILURE: Only {success_rate:.1f}% clips are valid")
    print(f"{'=' * 70}")


if __name__ == "__main__":
    main()
