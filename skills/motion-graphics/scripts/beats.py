# /// script
# requires-python = ">=3.10"
# dependencies = ["librosa>=0.11", "numpy"]
# ///
"""Znajduje uderzenia w utworze i zamienia je na numery klatek.

  uv run beats.py muzyka.mp3 --fps 30 --out beats.json
  uv run beats.py muzyka.mp3 --fps 30 --cuts 45,92,150

--cuts: klatki cięć liczone od początku utworu. Kod wyjścia 1, gdy któreś
cięcie leży dalej niż --tolerance klatek od najbliższego uderzenia.
"""
import argparse
import json
import sys

import librosa
import numpy as np


def analyse(path, fps):
    y, sr = librosa.load(path, sr=None, mono=True)
    onset = librosa.onset.onset_strength(y=y, sr=sr)
    _, idx = librosa.beat.beat_track(onset_envelope=onset, sr=sr, trim=False)
    if len(idx) < 4:
        sys.exit("Za mało wyraźnych uderzeń. Tnij według treści, nie według muzyki.")
    times = librosa.frames_to_time(idx, sr=sr)
    # Tempo z dopasowania prostej do wszystkich uderzeń: dokładniejsze niż
    # wartość zwracana przez beat_track.
    n = np.arange(len(times))
    period, start = np.polyfit(n, times, 1)
    drift = float(np.abs(times - (start + n * period)).max())
    strength = onset[idx]
    strong = strength >= np.quantile(strength, 0.75)
    return {
        "fps": fps,
        "duration_s": round(len(y) / sr, 3),
        "bpm": round(60 / period, 2),
        "max_drift_ms": round(drift * 1000),
        "beats": [
            {"frame": int(round(t * fps)), "time_s": round(float(t), 3), "strong": bool(s)}
            for t, s in zip(times, strong)
        ],
    }


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("audio")
    p.add_argument("--fps", type=float, default=30)
    p.add_argument("--out", help="zapisz wynik jako JSON")
    p.add_argument("--cuts", help="klatki cięć do sprawdzenia, np. 45,92,150")
    p.add_argument("--tolerance", type=int, default=2, help="dopuszczalna odległość w klatkach")
    a = p.parse_args()

    result = analyse(a.audio, a.fps)
    print(f"BPM {result['bpm']}, uderzeń {len(result['beats'])}, "
          f"największe odchylenie od równej siatki {result['max_drift_ms']} ms")
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)
        print(f"Zapisano {a.out}")
    if a.cuts:
        frames = np.array([b["frame"] for b in result["beats"]])
        failed = False
        for cut in (int(c) for c in a.cuts.split(",")):
            nearest = int(frames[np.abs(frames - cut).argmin()])
            ok = abs(cut - nearest) <= a.tolerance
            failed |= not ok
            print(f"{'OK ' if ok else 'ZLE'} cięcie {cut}, najbliższe uderzenie {nearest}")
        sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
