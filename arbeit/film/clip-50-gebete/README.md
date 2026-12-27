# Clip „50 Gebete am Tag?“ (26.12.2026, Fassung 3 vom 27.12.2026: Ben spricht alles, auch die Fragen)

Etwa 60 Sekunden, hochkant 1080 x 1920, 30 Bilder/s. Termin: Mo 04.01.2027 (Abend der Miradsch-Nacht laut Diyanet-Kalender). 0 Higgsfield-Credits: Alles ist per Programm gezeichnet.

**Regeln:** Der Prophet Muhammad ﷺ ist nie zu sehen, nur ein Licht. Musa nur als Name. Kein Felsendom in Jerusalem (erst 691 gebaut). Keine Musik, nur Wind, Tiefe und Wischer. Der Erzähler liest alles, niemand spricht „als“ Prophet.

**Quellen:** Koran 17:1 (Reise), Muslim 162 (Jerusalem), Bukhari 3207 und 3887 (50, 40, 30, 20, 10, 5), Muslim 173 (das Gebet wurde ihm „gegeben“, darum „Geschenk“), Bukhari 349 („Es sind fünf, und es sind fünfzig“). Andere Berichte zählen beim Verringern anders (Bukhari 349: jeweils die Hälfte, Muslim 162: je fünf). Der 27. Radschab ist nicht sicher überliefert.

**Propheten in den Himmeln (am 26.12.2026 auf Wunsch des Nutzers geprüft):** 1 Adam, 2 Yahya und Isa, 3 Yusuf, 4 Idris, 5 Harun, 6 Musa, 7 Ibrahim. So übereinstimmend in Bukhari 3207, Bukhari 3887 und Muslim 162. Zwei Berichte weichen ab: Bukhari 349 nennt nur Adam (1.) und Ibrahim (6.), die anderen Plätze lässt der Erzähler offen. Bukhari 7517 ordnet anders (Idris 2., Harun 4., Ibrahim 6., Musa 7.), der Erzähler sagt selbst, dass er einen Namen vergessen hat.

**Zweite Prüfung (27.12.2026):** Koran 17:1 nennt „die fernste Gebetsstätte“, nicht den Namen Jerusalem; der steht in Muslim 162, darum jetzt beide Quellen im Bild. Bukhari 3887: 50 Gebete, Musas Frage und Rat, Zehnerschritte (die englische Übersetzung lässt einen Schritt aus, Bukhari 3207 nennt alle). Bukhari 349: „Es sind fünf, und es sind fünfzig“ sagt Allah. Muslim 162: jedes zählt zehnfach. Datum: kein sicherer Beleg für den 27. Radschab (Islamweb, Fatwa 116141).

**Dateien:** `zeit.js` = Text und Untertitel, `zeiten.js` = gemessene Länge jeder Sprech-Zeile (`d`) und wenn vorhanden Wortzeiten (`w`), `film.js` = Bilder, `plan.js` = Zeitplan für den Ton, `ton.py` = Geräusche und Mischung.
**Stimme (27.12.2026):** Ben für alles, 11 vidIQ-Credits. Die Frauenstimme (Lea) gefiel dem Nutzer nicht. Rohdateien https://assets.vidiq.com/voiceovers/e8e9f47d-0be2-4db5-b7e7-ea87625f32ad/625a7743-cb21-49e6-a131-9d9a44542a83.mp3 und (Fragen g1, h1) https://assets.vidiq.com/voiceovers/e8e9f47d-0be2-4db5-b7e7-ea87625f32ad/c6723c3f-f5ac-4410-934e-e0fde660d850.mp3. Falle: Pausenpunkte „ ... “ im Text liest die Stimme als Kauderwelsch vor. Pausen lieber über eigene Sätze oder beim Zusammensetzen machen.
**Neue Stimme:** `v_<id>.wav` je Zeile ablegen, Längen in `zeiten.js` eintragen, dann `node plan.js`, `python3 ton.py`, `node dreh.js 0 2` und `node dreh.js 1 2`, Teile zusammenfügen. Bilder ansehen: `python3 dreh.py still 0 12 40`. Ohne Schrift: `film.html?ohne`.
