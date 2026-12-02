from gtts import gTTS
from pathlib import Path
import subprocess

DOSSIER = Path(__file__).resolve().parent
SORTIE = DOSSIER / "BaliseAndran_GTTS.mp3"
BRUT = DOSSIER / "brut_gtts.mp3"
TMP = DOSSIER / "tmp_gtts.wav"

PHRASE = "Balise de l'Andran, sud ouest, 12 kilomètres heure, 25 maximum."

gTTS(text=PHRASE, lang="fr").save(str(BRUT))
subprocess.run(["ffmpeg", "-y", "-i", str(BRUT), "-af", "adelay=500:all=1", str(TMP)], check=True)
subprocess.run(["ffmpeg", "-y", "-i", str(TMP), "-ac", "1", "-ar", "22050",
                "-codec:a", "libmp3lame", "-b:a", "48k", str(SORTIE)], check=True)
BRUT.unlink(missing_ok=True)
TMP.unlink(missing_ok=True)
print("Fichier créé :", SORTIE, SORTIE.stat().st_size, "octets")
