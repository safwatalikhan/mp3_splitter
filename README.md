# Stem Mixer – Demucs 6-Stem Audio Splitter & Mixer

A simple **Python GUI application** that allows you to:
- Load any audio file (`.mp3`, `.wav`, `.flac`)
- Automatically separate it into **6 stems** using [Demucs](https://github.com/facebookresearch/demucs):  
  `drums`, `bass`, `guitar`, `piano`, `vocals`, `other`
- Adjust the **volume of each stem** interactively
- Export the **custom mixed version** as a `.wav` file

This tool is ideal for musicians, audio engineers, or hobbyists who want to remix or isolate parts of a song quickly.

---

## Features
- Real-time stem volume control via sliders  
- Automatic stem separation with Demucs (`htdemucs_6s` model)  
- Save your mixed output as a WAV file  
- Cross-platform GUI using PyQt5  

---

## Requirements

You’ll need **Python 3.8+** installed.  
Then, install the following dependencies:

```bash
pip install pydub PyQt5 demucs
```

> **Note:**  
> - `ffmpeg` must be installed for `pydub` to handle most audio formats.  
> - You can install it via:
>   - **Ubuntu/Debian:** `sudo apt install ffmpeg`  
>   - **macOS (Homebrew):** `brew install ffmpeg`  
>   - **Windows:** Download from [ffmpeg.org/download.html](https://ffmpeg.org/download.html)

---

## Usage

1. Clone or download this repository.  
2. Open a terminal in the project directory.  
3. Run:

```bash
python splitter.py
```

4. Click **“Load Audio File”** to select your audio track.  
5. Wait while **Demucs** separates the stems (first run may take time).  
6. Adjust the sliders for each stem’s volume.  
7. Click **“Save Mixed Audio”** to export your new mix!

---

## Output Directory

Demucs automatically creates a folder for separated stems:
```
separated/
└── htdemucs_6s/
    └── <song_name>/
        ├── drums.wav
        ├── bass.wav
        ├── guitar.wav
        ├── piano.wav
        ├── vocals.wav
        └── other.wav
```

The mixed file you export will be wherever you choose to save it.

---

## Common Issues

### “Demucs not installed” Error
If you see this message:
> “Demucs not installed. Run: pip install demucs”

Simply install Demucs manually:
```bash
pip install demucs
```

### No Stems Loaded
Make sure Demucs has finished processing and generated the `separated/` folder.

### `ffmpeg` Missing
If pydub cannot load your file, install ffmpeg as described above.

---

## License
This project is released under the **MIT License**.  
Feel free to modify and use it for personal or research purposes.
