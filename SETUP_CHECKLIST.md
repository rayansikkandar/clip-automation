# Dataset Builder - Setup Checklist

Complete this checklist to get your dataset builder running.

## ✅ Prerequisites

- [ ] Python 3.8 or higher installed
  ```bash
  python --version
  # Should show Python 3.8+
  ```

- [ ] FFmpeg installed on system
  ```bash
  ffmpeg -version
  # Should show FFmpeg version info
  ```

  **If not installed:**
  ```bash
  # macOS
  brew install ffmpeg

  # Ubuntu/Debian
  sudo apt install ffmpeg
  ```

- [ ] At least 10GB free disk space
  ```bash
  df -h .
  ```

## ✅ Installation

- [ ] Install Python dependencies
  ```bash
  pip install -r requirements.txt
  ```

- [ ] Verify installation
  ```bash
  python -c "import yt_dlp, cv2; print('All dependencies installed!')"
  # Should print: All dependencies installed!
  ```

## ✅ Configuration

- [ ] Create your URL list
  ```bash
  cp youtube_urls.txt.example youtube_urls.txt
  ```

- [ ] Add YouTube URLs to the file
  ```bash
  # Edit youtube_urls.txt and add your URLs (one per line)
  nano youtube_urls.txt
  ```

  **Example content:**
  ```
  https://youtube.com/watch?v=VIDEO1
  https://youtube.com/watch?v=VIDEO2
  https://youtube.com/watch?v=VIDEO3
  ```

## ✅ Test Run

- [ ] Test with a single URL first
  ```bash
  python download_and_extract.py -u "https://youtube.com/watch?v=YOUR_TEST_VIDEO"
  ```

- [ ] Check output directory
  ```bash
  ls output/clips/
  # Should show clip_001.mp4, clip_002.mp4, etc.
  ```

- [ ] Verify clip quality
  ```bash
  python verify_clips.py output/clips/
  ```

## ✅ Full Run

If test run succeeded:

- [ ] Process full URL list
  ```bash
  python download_and_extract.py -f youtube_urls.txt
  ```

- [ ] Verify all clips
  ```bash
  python verify_clips.py output/clips/ --detailed
  ```

- [ ] Check total clips created
  ```bash
  ls output/clips/*.mp4 | wc -l
  # Shows number of clips
  ```

## ✅ Integration with Argus Labeler

- [ ] Copy clips to labeling tool
  ```bash
  cp output/clips/*.mp4 ../argus-labler/data/videos/
  ```

- [ ] Verify clips in labeler
  ```bash
  ls ../argus-labler/data/videos/*.mp4 | wc -l
  ```

- [ ] Start labeling tool
  ```bash
  cd ../argus-labler
  streamlit run app.py
  ```

## ✅ Cleanup (Optional)

- [ ] Remove source downloads (if kept)
  ```bash
  rm -rf output/downloads/
  ```

- [ ] Archive URL list
  ```bash
  cp youtube_urls.txt youtube_urls_$(date +%Y%m%d).txt
  ```

---

## 🎯 Success Criteria

You're ready to label when:

- ✅ All clips are in `output/clips/`
- ✅ Verification shows >90% valid clips
- ✅ Clips are sequentially numbered (clip_001, clip_002, etc.)
- ✅ Each clip is 25-35 seconds long
- ✅ Clips have minimum 640x480 resolution
- ✅ Clips are copied to argus-labler/data/videos/

---

## 🐛 Common Issues

**"ModuleNotFoundError: No module named 'yt_dlp'"**
```bash
pip install yt-dlp
```

**"ffmpeg: command not found"**
```bash
# macOS
brew install ffmpeg

# Ubuntu
sudo apt install ffmpeg
```

**"No videos downloaded successfully"**
- Check internet connection
- Verify URLs are valid
- Try URLs one at a time
- Some videos may be region-locked

**"Clips are too short"**
- Use longer source videos (>10 minutes)
- Adjust clip duration: `-d 25` or `-d 45`

**"Not enough disk space"**
- Free up space or use external drive
- Don't use `--keep-source` flag
- Process in smaller batches

---

## 📊 Recommended Workflow

For building a 600-clip dataset:

1. Find 20-30 YouTube videos (10-30 minutes each)
2. Create `youtube_urls.txt` with all URLs
3. Test with 2-3 URLs first
4. Run full pipeline: `python download_and_extract.py -f youtube_urls.txt`
5. Verify quality: `python verify_clips.py output/clips/ --detailed`
6. Copy to labeler: `cp output/clips/*.mp4 ../argus-labler/data/videos/`
7. Start labeling!

**Estimated time:**
- Finding videos: 30-60 minutes
- Downloading: 20-40 minutes
- Extracting: 10-20 minutes
- **Total: ~1-2 hours for 600 clips**

---

## 🚀 Ready to Start?

```bash
# Quick start command
python download_and_extract.py -f youtube_urls.txt

# That's it! 🎉
```

See [README.md](README.md) for detailed documentation.
See [QUICKSTART.md](QUICKSTART.md) for simplified guide.
