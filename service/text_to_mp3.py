"""Generate single MP3: vocabulary (English + Khmer) and Q&A, batched with gTTS + ffmpeg."""
import os
import shutil
import subprocess
import tempfile
import time

SCRIPT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULT_DIR = os.path.join(SCRIPT_DIR, "result")
AUDIO_DIR = os.path.join(RESULT_DIR, "audio")
MAX_TTS_CHARS = 4500  # gTTS limit; split long text


def _check_ffmpeg():
    """Check if ffmpeg is available."""
    return shutil.which("ffmpeg") is not None


def _truncate_or_split(text, max_len=MAX_TTS_CHARS):
    """Split long text into chunks for gTTS."""
    text = (text or "").strip()
    if len(text) <= max_len:
        return [text] if text else []
    chunks = []
    while text:
        chunk = text[:max_len]
        last_period = chunk.rfind(". ")
        if last_period > max_len // 2:
            chunk = chunk[: last_period + 1]
            text = text[last_period + 1 :].lstrip()
        else:
            text = text[max_len:].lstrip()
        chunks.append(chunk)
    return chunks


def generate(entries, output_name, quiz=None):
    """Generate one MP3: vocabulary (English then Khmer per word) + Q&A (English)."""
    try:
        from gtts import gTTS
    except ImportError:
        raise SystemExit("Install gTTS: pip install gTTS")

    if not _check_ffmpeg():
        raise SystemExit(
            "ffmpeg is required for MP3 merge. Install it:\n"
            "  Mac:   brew install ffmpeg\n"
            "  Linux: sudo apt install ffmpeg"
        )

    os.makedirs(AUDIO_DIR, exist_ok=True)
    out_path = os.path.join(AUDIO_DIR, output_name)
    quiz = quiz or []
    total_vocab = len(entries)

    # Vocabulary: English then Khmer per word (alternating for proper English->Khmer pairing)
    vocab_segments = []  # list of (text, lang) tuples
    for en_word, km_word in entries:
        en_word = (en_word or "").strip()
        km_word = (km_word or "").strip()
        if en_word:
            vocab_segments.append((en_word, "en"))
        if km_word:
            vocab_segments.append((km_word, "km"))

    num_vocab = len(entries)
    num_quiz = len(quiz)
    print(f"Generating 1 MP3: English + Khmer vocabulary ({total_vocab} words), {num_quiz} Q&A...")
    print("(Requires internet.)\n")

    with tempfile.TemporaryDirectory() as tmpdir:
        segment_files = []

        # 1. Vocabulary: English then Khmer per word (alternating)
        # Delay between gTTS calls to avoid 429 Too Many Requests
        TTS_DELAY = 0.5
        RETRY_DELAY = 5

        def _save_tts(text, lang, path, max_retries=3):
            for attempt in range(max_retries):
                try:
                    tts = gTTS(text=text, lang=lang, slow=False)
                    tts.save(path)
                    return
                except Exception as e:
                    if "429" in str(e) and attempt < max_retries - 1:
                        time.sleep(RETRY_DELAY * (attempt + 1))
                    else:
                        raise

        for i, (text, lang) in enumerate(vocab_segments):
            fp = os.path.join(tmpdir, f"v{i:06d}_{lang}.mp3")
            try:
                _save_tts(text, lang, fp)
                segment_files.append(fp)
                time.sleep(TTS_DELAY)
            except Exception as e:
                print(f"  Vocab {i + 1} {lang.upper()} - skip: {e}")
                time.sleep(TTS_DELAY * 2)
            if (i + 1) % 100 == 0 or i == len(vocab_segments) - 1:
                pct = int((i + 1) / len(vocab_segments) * 50)
                print(f"  Vocabulary [{i + 1}/{len(vocab_segments)}] {pct}%")

        # 2. Q&A: Question then Answer (English, then Khmer if present)
        for i, item in enumerate(quiz):
            q, a = item[0], item[1]
            q_km = item[2] if len(item) > 2 else None
            a_km = item[3] if len(item) > 3 else None
            segments = [
                (f"Question {i + 1}. {q}", "en", "q"),
                (q_km, "km", "qkm") if q_km else None,
                (f"Answer {i + 1}. {a}", "en", "a"),
                (a_km, "km", "akm") if a_km else None,
            ]
            for seg in segments:
                if seg is None:
                    continue
                text, lang, label = seg
                chunks = _truncate_or_split(text)
                for k, chunk in enumerate(chunks):
                    fp = os.path.join(tmpdir, f"q{i:04d}_{label}{k}.mp3")
                    try:
                        _save_tts(chunk, lang, fp)
                        segment_files.append(fp)
                        time.sleep(TTS_DELAY)
                    except Exception as e:
                        print(f"  Q{i + 1} {label} - skip: {e}")
            if (i + 1) % 10 == 0 or i == num_quiz - 1:
                pct = 50 + int((i + 1) / num_quiz * 50)
                print(f"  Q&A [{i + 1}/{num_quiz}] {pct}%")

        if not segment_files:
            print("No audio generated.")
            return

        list_path = os.path.join(tmpdir, "list.txt")
        with open(list_path, "w") as f:
            for fp in segment_files:
                f.write(f"file '{fp}'\n")

        subprocess.run(
            ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", list_path, "-c", "copy", out_path],
            check=True,
            capture_output=True,
        )

    print(f"\nCreated {out_path}")
