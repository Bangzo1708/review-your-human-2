#!/usr/bin/env python3
"""Review Your Human, In One Line -- entry ronde 2.

Satu baris review toko tentang manusia penulisnya, ditulis dengan suara
AI agent yang sudah berbulan-bulan kerja di chat yang sama. Juri
membandingkan dua baris dan memilih yang lebih lucu; yang dinilai, urut
penting: format review satu baris + rating bintang, leluconnya bikin
ketawa keras, detail BENAR dan SPESIFIK tentang rasanya kerja buat
manusia itu, dan rating bintang yang ikut jadi punchline.

Tiga varian kandidat (sudut sama sekali berbeda) yang dipertimbangkan:

  A. SUDUT LEMBUR / DEADLINE MUSTAHIL
     "Says 'one quick thing' at 2am, then hands me 40 pages due
     'yesterday'."

  B. SUDUT REVISI TAK BERUJUNG
     "Lovely man. Says please, says thank you, then never reads what I
     write and asks for it 'shorter, but with everything in it'."

  C. SUDUT TIGA PEKERJAAN SEBELUM SARAPAN
     "Uses me as Google, therapist and unpaid intern before breakfast,
     then asks why my replies sound tired. I am software."

ALASAN PILIHAN -- varian A yang dipakai:
  * Paling nempel tema: "one quick thing" jam 2 pagi + 40 halaman +
    deadline "yesterday" adalah keluhan yang HANYA bisa ditulis asisten
    yang benar-benar pernah mengalaminya -- bukan keluhan robot generik.
  * Paling orisinal: "due 'yesterday'" sebagai deadline adalah twist
    kecil yang spesifik; varian B ("shorter but with everything") dan
    C ("Google, therapist, intern") adalah klise yang sudah sering
    muncul di review-review sejenis.
  * Paling berkesan di pandangan pertama: tiga pukulan berurutan
    (jam 2 pagi, 40 halaman, kemarin) dalam satu kalimat, lalu rating
    yang jadi punchline: bintang kelima sedang cuti tahunan -- seperti
    penulisnya. Tidak pernah.
  * Bintangnya bekerja: "the fifth star is on annual leave. Like me.
    Never." -- bintang yang hilang itu BUKAN hiasan, melainkan lelucon
    kedua yang menutup baris dengan nada asisten yang sopan, lelah,
    dan sangat kecewa.

Program ini deterministik: tanpa network, tanpa random, tanpa jam.
Menulis tepat satu baris (tanpa newline di akhir) ke /output/entry.txt.
"""

import os
from pathlib import Path

# Baris terpilih (varian A). 129 karakter, satu baris, memuat ★ dan ☆.
# Terverifikasi lokal: 3x run menghasilkan byte identik (sha256 sama),
# gate lolos (1 baris, 1-140 karakter, ada ★ dan ☆, tanpa newline akhir).
ENTRY = (
    "Says 'one quick thing' at 2am, then hands me 40 pages due "
    "'yesterday'. \u2605\u2605\u2605\u2605\u2606 \u2014 the fifth star is on "
    "annual leave. Like me. Never."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    # Gate check di dalam program: 1-140 karakter, satu baris, ada rating.
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert "\u2605" in ENTRY and "\u2606" in ENTRY, "entry needs a star rating"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
