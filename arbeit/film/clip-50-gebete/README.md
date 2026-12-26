# Clip „50 Gebete am Tag?“ (26.12.2026, Entwurf)

Etwa 60 Sekunden, hochkant 1080 x 1920, 30 Bilder/s. Termin: Mo 04.01.2027 (Abend der Miradsch-Nacht laut Diyanet-Kalender). 0 Higgsfield-Credits: Alles ist per Programm gezeichnet.

**Regeln:** Der Prophet Muhammad ﷺ ist nie zu sehen, nur ein Licht. Musa nur als Name. Kein Felsendom in Jerusalem (erst 691 gebaut). Keine Musik, nur Wind, Tiefe und Wischer. Der Erzähler liest alles, niemand spricht „als“ Prophet.

**Quellen:** Koran 17:1 (Reise), Muslim 162 (Jerusalem), Bukhari 3887 (sieben Himmel, 50, 40, 30, 20, 10, 5), Bukhari 349 („Es sind fünf, und es sind fünfzig“). Andere Berichte zählen beim Verringern anders (Bukhari 349: jeweils die Hälfte, Muslim 162: je fünf). Der 27. Radschab ist nicht sicher überliefert.

**Dateien:** `zeit.js` = Text und Untertitel, `zeiten.js` = gemessene Länge jeder Sprech-Zeile (`d`) und wenn vorhanden Wortzeiten (`w`), `film.js` = Bilder, `plan.js` = Zeitplan für den Ton, `ton.py` = Geräusche und Mischung.
**Neue Stimme:** `v_<id>.wav` je Zeile ablegen, Längen in `zeiten.js` eintragen, dann `node plan.js`, `python3 ton.py`, `node dreh.js 0 2` und `node dreh.js 1 2`, Teile zusammenfügen. Bilder ansehen: `python3 dreh.py still 0 12 40`. Ohne Schrift: `film.html?ohne`.
