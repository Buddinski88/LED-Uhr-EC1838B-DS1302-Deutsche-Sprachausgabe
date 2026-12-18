#!/usr/bin/env python3
"""
Bereitet die Sprachdateien der Rotation LED Uhr EC1838B fuer die
deutsche Firmware auf.

Aufruf:
    python sprachdateien.py <Ordner 02 von der Uhr>
Ergebnis:
    Ordner "02_neu" mit allen 39 Dateien (gleiche Namen, gleiches Format)

Was passiert:
  * Stille vor und nach jedem Wort wird gekuerzt, die Lautstaerke angeglichen.
  * 30O.wav wird zu "ein" (aus dem Anfang von 01.wav), fuer "ein Uhr"
    und "einundzwanzig".
  * 36dc.wav / 37df.wav werden zu "Grad Celsius" / "Grad Fahrenheit".

Benoetigt Python 3 und numpy (pip install numpy).
"""
import glob
import os
import sys
import wave

import numpy as np

SR = 11025


def load(path):
    with wave.open(path) as w:
        if (w.getnchannels(), w.getsampwidth(), w.getframerate()) != (1, 1, SR):
            sys.exit(f"Unerwartetes Format: {path}")
        return (np.frombuffer(w.readframes(10**7), np.uint8).astype("f4") - 128) / 128


def save(path, a):
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(1)
        w.setframerate(SR)
        w.writeframes((a * 127 + 128).round().clip(0, 255).astype(np.uint8).tobytes())


def env(a):
    return np.sqrt(np.convolve(a**2, np.ones(110) / 110, "same"))


def special(src, name, a):
    if name == "30O.wav":                       # "Oh" -> "ein"
        a = load(os.path.join(src, "01.wav"))
        a = a - np.median(a)
        a = a[:int(.345 * SR)].copy()
        k = int(.035 * SR)
        a[-k:] *= np.linspace(1, 0, k)
    if name[:2] in ("36", "37"):                # "degrees ..." -> "Grad ..."
        a = a[int(.985 * SR):]
        if name[:2] == "37":
            c = load(os.path.join(src, "36dc.wav"))
            c = c - np.median(c)
            a = np.concatenate([c[int(.985 * SR):int(1.285 * SR)], a])
    return a


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = sys.argv[1]
    files = sorted(glob.glob(os.path.join(src, "*.wav")))
    names = [os.path.basename(f) for f in files]
    for need in ("01.wav", "30O.wav", "36dc.wav", "37df.wav"):
        if need not in names:
            sys.exit(f"{need} fehlt. Bitte den originalen Ordner 02 angeben.")
    os.makedirs("02_neu", exist_ok=True)

    for path, name in zip(files, names):
        a = load(path)
        a = a - np.median(a)
        a = special(src, name, a)
        n = len(a)
        e = env(a)
        i = np.where(e > .0032)[0]
        k = int(name[:2])
        post = .0 if k in (34, 30) else .01 if k < 28 else .12 if k == 31 else .07
        tail = .005 if k in (34, 30) else .03
        b = a[max(0, i[0] - int(.02 * SR)):min(n, i[-1] + int(tail * SR))].copy()

        q = np.convolve(env(b), np.ones(220) / 220, "same")
        b = b * np.clip((.06 / np.maximum(q, .004)) ** .7, 1, 4)   # leise Laute anheben
        act = b[env(b) > .15 * e.max()]
        b = b * min(.22 / act.std(), 3)                              # Lautstaerke angleichen
        if abs(b).max() > .95:                                       # sanft begrenzen
            b = np.where(abs(b) > .7, np.sign(b) * (.7 + .25 * np.tanh((abs(b) - .7) / .25)), b)
        m = 80
        b[:m] *= np.linspace(0, 1, m)
        b[-2 * m:] *= np.linspace(1, 0, 2 * m)
        b = np.concatenate([b, np.zeros(int(post * SR), "f4")])
        save(os.path.join("02_neu", name), b)

    print(f"Fertig: {len(files)} Dateien im Ordner 02_neu")


if __name__ == "__main__":
    main()
