from gtts import gTTS
from pathlib import Path
import subprocess

DOSSIER = Path(__file__).resolve().parent
TMP = DOSSIER / "tmp_directions"
TMP.mkdir(exist_ok=True)
SORTIE = DOSSIER / "directions_16.mp3"

DIRECTIONS = ["nord", "nord-nord-est", "nord-est", "este-nord-est",
              "este", "este-sud-est", "sud-est", "sud-sud-est",
              "sud", "sud-sud-ouest", "sud-ouest", "ouest-sud-ouest",
              "ouest", "ouest-nord-ouest", "nord-ouest", "nord-nord-ouest"]

def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-y", *args], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

FORMAT = ["-ac", "1", "-ar", "22050", "-codec:a", "libmp3lame", "-b:a", "48k"]

silence = TMP / "silence.mp3"
ffmpeg("-f", "lavfi", "-i", "anullsrc=r=22050:cl=mono", "-t", "1", *FORMAT, str(silence))

fichiers = []
for i, d in enumerate(DIRECTIONS):
    brut = TMP / f"brut_{i:02d}.mp3"
    final = TMP / f"dir_{i:02d}.mp3"
    gTTS(text=d, lang="fr").save(str(brut))
    ffmpeg("-i", str(brut), *FORMAT, str(final))
    fichiers.append(final)
    print("OK", i + 1, d)

with open(TMP / "liste.txt", "w", encoding="utf-8") as f:
    for i, fichier in enumerate(fichiers):
        f.write(f"file '{fichier.name}'\n")
        if i < len(fichiers) - 1:
            f.write(f"file '{silence.name}'\n")

ffmpeg("-f", "concat", "-safe", "0", "-i", str(TMP / "liste.txt"), *FORMAT, str(SORTIE))
print("Fichier créé :", SORTIE.name, SORTIE.stat().st_size, "octets")
