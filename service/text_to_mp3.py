"""Generate single MP3 audio with all vocabulary words using gTTS + ffmpeg."""
import os
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed

SCRIPT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULT_DIR = os.path.join(SCRIPT_DIR, "result")
AUDIO_DIR = os.path.join(RESULT_DIR, "audio")
BATCH_SIZE = 30  # words per gTTS call
MAX_WORKERS = 5  # parallel batches


def _check_ffmpeg():
    """Check if ffmpeg is available."""
    return shutil.which("ffmpeg") is not None


def _generate_batch(args):
    """Generate MP3 for a batch of words. Returns (index, filepath) or (index, None)."""
    idx, batch_text, out_path = args
    try:
        from gtts import gTTS

        tts = gTTS(text=batch_text, lang="en", slow=False)
        tts.save(out_path)
        return (idx, out_path)
    except Exception as e:
        return (idx, None)


def generate(words, output_name):
    """Generate one MP3 file with all words spoken in sequence."""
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
    total = len(words)

    if os.path.exists(out_path):
        print(f"MP3 exists, skip: {out_path}")
        return

    # Batch words: "word1. word2. word3." for natural pauses
    batches = []
    for i in range(0, total, BATCH_SIZE):
        chunk = words[i : i + BATCH_SIZE]
        batches.append(". ".join(chunk) + ("." if chunk else ""))

    num_batches = len(batches)
    print(f"Generating 1 MP3 with {total} words ({num_batches} batches, {MAX_WORKERS} parallel)...")
    print("(Requires internet.)\n")

    with tempfile.TemporaryDirectory() as tmpdir:
        tasks = [
            (i, text, os.path.join(tmpdir, f"{i:04d}.mp3"))
            for i, text in enumerate(batches)
        ]

        results = {}
        done = 0
        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            futures = {executor.submit(_generate_batch, t): t[0] for t in tasks}
            for future in as_completed(futures):
                idx, fp = future.result()
                results[idx] = fp
                done += 1
                pct = int(done / num_batches * 100)
                print(f"[{done}/{num_batches}] {pct}%")

        files = [results[i] for i in range(num_batches) if results[i] is not None]

        if not files:
            print("No audio generated.")
            return

        list_path = os.path.join(tmpdir, "list.txt")
        with open(list_path, "w") as f:
            for fp in files:
                f.write(f"file '{fp}'\n")

        subprocess.run(
            ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", list_path, "-c", "copy", out_path],
            check=True,
            capture_output=True,
        )

    print(f"\nCreated {out_path}")
