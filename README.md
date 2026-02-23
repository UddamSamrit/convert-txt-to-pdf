
# Convert txt to pdf
## Author: Samrit Uddam

## How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/UddamSamrit/convert-txt-to-pdf.git
   cd convert-txt-to-pdf
   ```

2. **Create a virtual environment and install dependencies:**
   ```bash
   python -m venv .venv
   .venv/bin/pip install -r requirements.txt
   ```
   **MP3 requires ffmpeg:** `brew install ffmpeg` (Mac) or `sudo apt install ffmpeg` (Linux)

3. **Generate PDF + MP3 (default: Promissed-Land.txt):**
   ```bash
   .venv/bin/python main.py
   .venv/bin/python main.py Promissed-Land.txt
   ```
   Output: `result/pdf/Promissed-Land.pdf` and `result/audio/Promissed-Land.mp3`

4. **PDF only (skip MP3):**
   ```bash
   .venv/bin/python main.py --no-mp3
   ```

5. **MP3 only (skip PDF):**
   ```bash
   .venv/bin/python main.py --no-pdf
   ```

