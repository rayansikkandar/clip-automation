# Quick Start Guide

Get clips ready in 5 minutes!

## Step 1: Install Dependencies

```bash
# Install Python packages
pip install -r requirements.txt

# Install FFmpeg (if not already installed)
# macOS:
brew install ffmpeg

# Ubuntu/Debian:
# sudo apt install ffmpeg
```

## Step 2: Create Your URL List

```bash
# Copy the template
cp youtube_urls.txt.example youtube_urls.txt

# Edit the file and add your YouTube URLs
nano youtube_urls.txt
# Or open in your favorite editor
```

**Example youtube_urls.txt:**
```
# Retail theft videos
https://youtube.com/watch?v=VIDEO_ID_1
https://youtube.com/watch?v=VIDEO_ID_2
https://youtube.com/watch?v=VIDEO_ID_3
```

## Step 3: Run!

```bash
# Process all URLs
python download_and_extract.py -f youtube_urls.txt
```

That's it! Your clips will be in `output/clips/`

---

## Test First

Before processing many videos, test with one:

```bash
# Test with single URL
python download_and_extract.py -u "https://youtube.com/watch?v=VIDEO_ID"

# Check the output
ls output/clips/

# Verify quality
python verify_clips.py output/clips/
```

If the test looks good, process your full URL list!

---

## Common Commands

```bash
# Basic usage
python download_and_extract.py -f youtube_urls.txt

# Custom clip duration (45 seconds)
python download_and_extract.py -f youtube_urls.txt -d 45

# Keep source videos
python download_and_extract.py -f youtube_urls.txt --keep-source

# Verify clips
python verify_clips.py output/clips/

# Copy to labeling tool
cp output/clips/*.mp4 ../argus-labler/data/videos/
```

---

## What You'll See

```
📊 Processing 10 video(s)
⏱️  Clip duration: 30 seconds
📁 Output: output/clips/

======================================================================
STEP 1: DOWNLOADING VIDEOS
======================================================================
[1/10] https://youtube.com/watch?v=...
   ✅ Retail Theft Compilation
   Duration: 600s
...

======================================================================
STEP 2: EXTRACTING CLIPS
======================================================================
[1/10] Retail Theft Compilation.mp4
   Extracting 30s clips...
   ✅ Extracted 20 clips
...

======================================================================
STEP 3: ORGANIZING CLIPS
======================================================================
✅ Renamed all clips sequentially

======================================================================
STEP 4: VERIFYING CLIPS
======================================================================
📊 Verification Results:
   Total clips: 200
   Valid clips: 198

======================================================================
✅ COMPLETE!
======================================================================
📁 Location: output/clips/
📊 Total clips: 198

Ready for labeling! 🚀
```

---

## Troubleshooting

**"yt-dlp not found"**
```bash
pip install yt-dlp
```

**"FFmpeg not found"**
```bash
# macOS
brew install ffmpeg

# Ubuntu
sudo apt install ffmpeg

# Verify
ffmpeg -version
```

**"No videos downloaded"**
- Check URLs are valid
- Try one URL at a time
- Some videos may be region-locked

---

## Next Steps

1. ✅ Clips are in `output/clips/`
2. Copy to labeling tool: `cp output/clips/*.mp4 ../argus-labler/data/videos/`
3. Start labeling: `cd ../argus-labler && streamlit run app.py`

See [README.md](README.md) for detailed documentation.
