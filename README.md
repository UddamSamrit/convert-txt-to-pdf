# Promised Land Vocabulary

English–Khmer–IPA vocabulary from Barack Obama's *A Promised Land*.

## How to Run

1. **Create a virtual environment and install dependencies:**
   ```bash
   python -m venv .venv
   .venv/bin/pip install -r requirements.txt
   ```

2. **Generate PDF (default: Promissed-Land.txt):**
   ```bash
   .venv/bin/python text_to_pdf.py
   ```
   Output: `result/Promissed-Land.pdf`

3. **Generate PDF from another file in `data/`:**
   ```bash
   .venv/bin/python text_to_pdf.py OtherFile.txt
   ```
   Output: `result/OtherFile.pdf`

## Git

Initialize and make an initial commit:

```bash
git init
git add .
git commit -m "Initial commit"
```
