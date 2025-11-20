# Video Dataset Builder

Tool for downloading YouTube videos and extracting training clips for Argus Labeler.

## Overview

This tool automates the process of:
1. Downloading videos from YouTube
2. Extracting fixed-length clips (default: 30 seconds)
3. Organizing clips with sequential naming (clip_001.mp4, clip_002.mp4, etc.)
4. Verifying clip quality
5. Preparing clips for the Argus labeling tool

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

**System Requirements:**
- Python 3.8+
- FFmpeg (must be installed on your system)
- ~10GB free disk space

**Install FFmpeg:**

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Windows
# Download from: https://ffmpeg.org/download.html
```

### 2. Create URL List

```bash
cp youtube_urls.txt.example youtube_urls.txt
# Edit youtube_urls.txt and add your YouTube URLs (one per line)
```

### 3. Run

```bash
python download_and_extract.py -f youtube_urls.txt
```

That's it! Your clips will be in `output/clips/`

---

## Usage Examples

### Basic Usage

```bash
# Download and extract from URL file
python download_and_extract.py -f youtube_urls.txt

# Single URL
python download_and_extract.py -u "https://youtube.com/watch?v=VIDEO_ID"

# Multiple URLs from command line
python download_and_extract.py -u URL1 -u URL2 -u URL3
```

### Custom Options

```bash
# 45-second clips instead of 30
python download_and_extract.py -f urls.txt -d 45

# Custom output directory
python download_and_extract.py -f urls.txt -o my_clips/

# Keep source videos (don't delete after extraction)
python download_and_extract.py -f urls.txt --keep-source
```

### Two-Step Process

If you want more control, you can split the download and extraction steps:

```bash
# Step 1: Download only
python download_only.py -f youtube_urls.txt

# Step 2: Extract clips from downloads
python extract_only.py -i output/downloads/ -o output/clips/
```

### Utility Scripts

```bash
# Verify clips are valid
python verify_clips.py output/clips/

# Verify with custom quality thresholds
python verify_clips.py output/clips/ --min-duration 15 --min-width 1280 --min-height 720

# Show detailed statistics
python verify_clips.py output/clips/ --detailed

# Rename clips sequentially
python rename_sequential.py output/clips/

# Rename with custom prefix and starting number
python rename_sequential.py output/clips/ --prefix video --start 100

# Dry run (see what would be renamed)
python rename_sequential.py output/clips/ --dry-run
```

---

## URL File Format

Create `youtube_urls.txt` with one URL per line:

```
# Shoplifting compilations
https://youtube.com/watch?v=VIDEO1
https://youtube.com/watch?v=VIDEO2

# Individual incidents
https://youtube.com/watch?v=VIDEO3

# Normal shopping (for contrast)
https://youtube.com/watch?v=VIDEO4

# Lines starting with # are comments
# Blank lines are ignored
```

**Tips for Finding Videos:**
- Search for "retail theft caught on camera"
- Search for "shoplifting surveillance footage"
- Search for "security camera theft"
- Look for compilation videos (longer videos = more clips)
- Mix theft and normal shopping behavior for balanced dataset

---

## Output Structure

```
dataset-builder/
├── output/
│   ├── downloads/          # Source videos (deleted unless --keep-source)
│   │   ├── Video1.mp4
│   │   └── Video2.mp4
│   └── clips/              # Final training clips ✅
│       ├── clip_001.mp4
│       ├── clip_002.mp4
│       ├── clip_003.mp4
│       └── ...clip_600.mp4
```

---

## Scripts Reference

### download_and_extract.py

Main all-in-one script that downloads videos and extracts clips.

**Options:**
- `-f, --file FILE` - Text file with URLs (one per line)
- `-u, --url URL` - YouTube URL (can specify multiple)
- `-d, --duration N` - Clip duration in seconds (default: 30)
- `-o, --output DIR` - Output directory for clips (default: output/clips)
- `--keep-source` - Keep downloaded source videos

**Example Output:**
```
📊 Processing 5 video(s)
⏱️  Clip duration: 30 seconds
📁 Output: output/clips/

======================================================================
STEP 1: DOWNLOADING VIDEOS
======================================================================

[1/5] https://youtube.com/watch?v=...
   ✅ Retail Theft Compilation 2024
   Duration: 600s

======================================================================
STEP 2: EXTRACTING CLIPS
======================================================================

[1/5] Retail Theft Compilation 2024.mp4
   Extracting 30s clips...
   ✅ Extracted 20 clips

======================================================================
STEP 3: ORGANIZING CLIPS
======================================================================
✅ Renamed all clips sequentially

======================================================================
STEP 4: VERIFYING CLIPS
======================================================================

📊 Verification Results:
   Total clips: 100
   Valid clips: 98
   ⚠️  Warnings: 2

======================================================================
STEP 5: CLEANUP
======================================================================
✅ Removed source videos from output/downloads/

======================================================================
✅ COMPLETE!
======================================================================
📁 Location: output/clips/
📊 Total clips: 98

Ready for labeling! 🚀
```

### download_only.py

Download videos without extraction.

**Options:**
- `-f, --file FILE` - Text file with URLs
- `-u, --url URL` - YouTube URL (can specify multiple)
- `-o, --output DIR` - Output directory (default: output/downloads)

### extract_only.py

Extract clips from already-downloaded videos.

**Options:**
- `-i, --input DIR` - Input directory with videos (required)
- `-o, --output DIR` - Output directory for clips (default: output/clips)
- `-d, --duration N` - Clip duration in seconds (default: 30)

### verify_clips.py

Check if all clips are valid and report issues.

**Options:**
- `clips_dir` - Directory containing clips to verify (required)
- `--min-duration N` - Minimum duration in seconds (default: 10)
- `--min-width N` - Minimum width in pixels (default: 640)
- `--min-height N` - Minimum height in pixels (default: 480)
- `--detailed` - Show detailed statistics for all clips

**Example Output:**
```
======================================================================
VERIFYING CLIPS
======================================================================
✅ clip_001.mp4: 30.0s, 1920x1080, 30.0fps
✅ clip_002.mp4: 30.0s, 1920x1080, 30.0fps
⚠️  clip_003.mp4: Too short (8.5s)
✅ clip_004.mp4: 30.0s, 1280x720, 29.97fps

======================================================================
VERIFICATION SUMMARY
======================================================================
📊 Total clips: 100
✅ Valid clips: 98
⚠️  Warnings: 2
   - clip_003.mp4: Too short (8.5s)
   - clip_087.mp4: Low resolution (640x480)

======================================================================
✅ SUCCESS: 98.0% clips are valid
======================================================================
```

### rename_sequential.py

Rename clips to sequential format.

**Options:**
- `clips_dir` - Directory containing clips to rename (required)
- `--prefix PREFIX` - Prefix for renamed files (default: clip)
- `--start N` - Starting number (default: 1)
- `--dry-run` - Show what would be renamed without actually renaming

---

## Integration with Argus Labeler

Once you have your clips, copy them to the Argus Labeler:

```bash
# Copy clips to labeler
cp output/clips/*.mp4 ../argus-labler/data/videos/

# Or move them
mv output/clips/*.mp4 ../argus-labler/data/videos/
```

Then start the labeling tool:

```bash
cd ../argus-labler
streamlit run app.py
```

---

## Troubleshooting

### "yt-dlp not found"

```bash
pip install yt-dlp
```

### "FFmpeg not found"

FFmpeg must be installed on your system:

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Windows
# Download from: https://ffmpeg.org/download.html
# Add to PATH
```

Verify installation:
```bash
ffmpeg -version
```

### Video unavailable / Download failed

- Some videos are region-locked or private
- Some videos may be removed or taken down
- Try different search terms
- Use VPN if needed for region-locked content
- The script will skip failed videos and continue

### Clips too short / too long

Adjust the clip duration with the `-d` flag:

```bash
# 25-second clips
python download_and_extract.py -f urls.txt -d 25

# 45-second clips
python download_and_extract.py -f urls.txt -d 45
```

**Recommended clip durations:**
- Minimum: 15 seconds (enough context for behavior analysis)
- Default: 30 seconds (good balance)
- Maximum: 45 seconds (longer clips take more time to label)

### Low quality clips

The verification script will flag clips with issues:

```bash
python verify_clips.py output/clips/ --detailed
```

To set higher quality standards:

```bash
python verify_clips.py output/clips/ \
  --min-duration 20 \
  --min-width 1280 \
  --min-height 720
```

### Out of disk space

- Each downloaded video can be 50-500MB
- Extracted clips are smaller (typically 5-20MB each)
- Use `--keep-source` only if you need the original videos
- Default behavior: deletes source videos after extraction

Estimate disk space needed:
- Downloads (temporary): ~500MB per hour of video
- Clips (permanent): ~10MB per 30-second clip
- For 600 clips: ~6GB needed

---

## Performance

**Download Speed:**
- Depends on internet connection
- Typical: 2-5 minutes per hour of video

**Extraction Speed:**
- Uses FFmpeg with `-c copy` (no re-encoding)
- Very fast: ~1 second per clip
- 100 clips: ~2 minutes

**Full Pipeline:**
- Download 10 hours of video: ~30 minutes
- Extract 1200 clips: ~20 minutes
- Total: ~50 minutes for 1200 clips

---

## Tips & Best Practices

### Building a Quality Dataset

1. **Mix sources**: Don't download only from one channel
2. **Vary scenarios**: Different stores, lighting, camera angles
3. **Balance classes**: 50/50 mix of theft and normal behavior
4. **Check quality**: Run verification before starting labeling
5. **Remove duplicates**: Some compilation videos may have duplicates

### Efficient Workflow

```bash
# 1. Create URL list (30-60 videos)
nano youtube_urls.txt

# 2. Test with one video first
python download_and_extract.py -u "https://youtube.com/watch?v=TEST" -d 30

# 3. Check the output
ls output/clips/
python verify_clips.py output/clips/

# 4. If good, run full batch
python download_and_extract.py -f youtube_urls.txt

# 5. Verify all clips
python verify_clips.py output/clips/ --detailed

# 6. Copy to labeler
cp output/clips/*.mp4 ../argus-labler/data/videos/

# 7. Start labeling!
cd ../argus-labler && streamlit run app.py
```

### Organizing Large Datasets

For 1000+ clips, organize in batches:

```bash
# Batch 1: Clips 1-300
python download_and_extract.py -f batch1_urls.txt -o batch1/clips

# Batch 2: Clips 301-600
python download_and_extract.py -f batch2_urls.txt -o batch2/clips

# Combine and renumber
cp batch1/clips/*.mp4 all_clips/
cp batch2/clips/*.mp4 all_clips/
python rename_sequential.py all_clips/
```

---

## FAQ

**Q: How many URLs do I need for 600 clips?**
A: Depends on video length. For 30-second clips:
- 10-minute videos → ~20 clips each → need ~30 videos
- 20-minute videos → ~40 clips each → need ~15 videos
- Mix of both → ~20-25 videos

**Q: Can I use videos from other sources (not YouTube)?**
A: Yes! If you have local videos, use `extract_only.py`:
```bash
python extract_only.py -i /path/to/videos/ -o output/clips/
```

**Q: What if I want different clip lengths for different videos?**
A: Run the script multiple times with different durations, then combine:
```bash
python download_and_extract.py -f short_videos.txt -d 20 -o clips_20s/
python download_and_extract.py -f long_videos.txt -d 45 -o clips_45s/
cp clips_*/*.mp4 all_clips/
python rename_sequential.py all_clips/
```

**Q: Can I download and extract in parallel?**
A: The script processes sequentially for stability. For parallel processing:
```bash
# Split URL list
split -l 10 youtube_urls.txt batch_

# Run in separate terminals
python download_and_extract.py -f batch_aa -o batch1/clips &
python download_and_extract.py -f batch_ab -o batch2/clips &
```

**Q: How do I resume if the script fails partway?**
A: Failed downloads are skipped automatically. To continue:
```bash
# Remove already-processed URLs from youtube_urls.txt
# Then run again
python download_and_extract.py -f youtube_urls.txt
```

---

## Project Structure

```
dataset-builder/
├── download_and_extract.py     # Main all-in-one script
├── download_only.py            # Download videos only
├── extract_only.py             # Extract clips from local videos
├── verify_clips.py             # Verify clip quality
├── rename_sequential.py        # Rename clips sequentially
├── requirements.txt            # Python dependencies
├── youtube_urls.txt.example    # Template for URL list
├── README.md                   # This file
└── output/                     # Generated automatically
    ├── downloads/              # Source videos (temporary)
    └── clips/                  # Final clips (permanent)
```

---

## License

This tool is built for the Argus Labeler project for retail theft detection training data.

---

## Support

For issues or questions:
- Check this README
- Verify FFmpeg is installed: `ffmpeg -version`
- Check Python version: `python --version` (need 3.8+)
- Test with a single URL first before batch processing

---

Built for speed. Built for scale. Built for Argus Labeler. 🚀
