from gtts import gTTS
from pathlib import Path
import subprocess

DOSSIER = Path(__file__).resolve().parent
SORTIE = DOSSIER / "variantes"
SORTIE.mkdir(exist_ok=True)

VARIANTES = [
    ("01_sud-est_km_singulier",
     "Balise de l'Andran, sud-est, 7 kilomètre heure, 10 maximum."),
    ("02_sud-est_km_pluriel",
     "Balise de l'Andran, sud-est, 7 kilomètres heure, 10 maximum."),
    ("03_sud_est_sans_tiret",
     "Balise de l'Andran, sud est, 7 kilomètres heure, 10 maximum."),
    ("04_kmh_par_heure",
     "Balise de l'Andran, sud-est, 7 kilomètres par heure, 10 maximum."),
    ("05_maximum_kmh",
     "Balise de l'Andran, sud-est, 7 kilomètres heure, 10 kilomètres heure maximum."),
    ("06_rafale",
     "Balise de l'Andran, sud-est, 7 kilomètres heure, rafales à 10."),
    ("07_vent_moyen_maxi",
     "Balise de l'Andran, sud-est, vent moyen 7, maximum 10 kilomètres heure."),
    ("08_nord_nord_est",
     "Balise de l'Andran, nord-nord-est, 12 kilomètres heure, 25 maximum."),
    ("09_ouest_sud_ouest",
     "Balise de l'Andran, ouest-sud-ouest, 18 kilomètres heure, 32 maximum."),
    ("10_calme",
     "Balise de l'Andran, nord, 0 kilomètre heure, 3 maximum."),
]

for nom, phrase in VARIANTES:
    brut = SORTIE / "brut.mp3"
    tmp = SORTIE / "tmp.wav"
    final = SORTIE / f"{nom}.mp3"
    try:
        gTTS(text=phrase, lang="fr").save(str(brut))
        subprocess.run(["ffmpeg", "-y", "-i", str(brut), "-af", "adelay=500:all=1", str(tmp)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["ffmpeg", "-y", "-i", str(tmp), "-ac", "1", "-ar", "22050",
                        "-codec:a", "libmp3lame", "-b:a", "48k", str(final)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("OK", final.name, final.stat().st_size, "octets")
    except Exception as exc:
        print("ERREUR", nom, exc)
    finally:
        brut.unlink(missing_ok=True)
        tmp.unlink(missing_ok=True)
