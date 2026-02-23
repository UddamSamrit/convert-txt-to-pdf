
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

3. **Generate PDF (default: Promissed-Land.txt):**
   ```bash
   .venv/bin/python text_to_pdf.py
   ```
   Output: `result/Promissed-Land.pdf`

4. **Generate PDF from another file in `data/`:**
   ```bash
   .venv/bin/python text_to_pdf.py OtherFile.txt
   ```
   Output: `result/OtherFile.pdf`

