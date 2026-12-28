# Anleitung für Claude (Projekt „Zakiya“, früher „Islam verstehen“)

App und Internetseite heißen **Zakiya**, die Filmserie heißt **Spuren des Lichts** (festgelegt am 24.12.2026). Nur die Adresse und der Ordnername heißen noch islam-verstehen.

## Arbeitsweise
- Antworten auf Deutsch, einfach und kurz. Claude übernimmt alles Technische.
- Schritt für Schritt arbeiten, keine parallelen Agenten.
- Bei „weiter“: den nächsten Punkt aus PLAN.md erledigen, testen, bauen, veröffentlichen, kurz berichten, PLAN.md nachführen.

## Feste Regeln für den Inhalt
- Schreibweise der Namen überall gleich (24.12.2026): Muhammad, Khalid, Bukhari. Nicht Mohammed, Chalid, Buchari. Weiter mit Ch: Chadidscha, Chaibar. Die App setzt ﷺ selbst hinter „Muhammad“; heißt jemand anderes nur „Muhammad“, dann `<span class="an">Muhammad</span>` schreiben.
- Nur authentische, geprüfte Angaben. Jede neue Koran- oder Hadith-Stelle vorher online prüfen (quran.com, sunnah.com, api.alquran.cloud). Nichts erfinden.
- Spannend wie ein Roman, aber Spannung nur durch Aufbau (Einstieg mitten im Geschehen, Rückblende, Cliffhanger), nie durch neue Fakten. Zuschreibungen behalten („Ibn Ischaq erzählt“, „Die Ausleger sagen“).
- Belege im Feld `f`: Ampel g = sicher, y = umstritten oder spätere Überlieferung, r = schwach.
- „Stimmt das?“ (Wunsch des Nutzers vom 24.12.2026): Gerüchte, Volksmund, Bibelgeschichten und schwache Hadithe nicht weglassen, sondern ansprechen und klar einordnen. In der App als `STIMMT` in inhalt.js (Urteile: ja, halb, bibel, schwach, volk), erscheint im Kapitel und auf der Seite #stimmt. In den Filmen kurz vor der Vorschau. Nie vorschnell „nur Gerücht“ sagen: jede Einordnung einzeln prüfen (Beispiel Rippe: Bukhari 3331, ohne Namen Hawwa). Gilt allgemein: Jedes neue Kapitel und jede neue Folge bekommt passende Einträge (was hat man dazu schon gehört?). Ist etwas offen, sagen „das weiß man nicht“.
- Sunniten und Schiiten: nur Information, ausgewogen, beide Sichten fair.
- Bilder in der App: keine Menschen und keine Gesichter (Embleme sind SVG ohne Personen).
- Anime-Filme: Propheten, Kalifen, alle Gefährten (auch Khalid, Bilal, Salman, Musab) und die Familie des Propheten nie mit Gesicht oder Haaren, ohne Ausnahme: nur von hinten, mit Umhang und Licht statt Gesicht (Entscheidung des Nutzers vom 24.12.2026: im Zweifel die strengere Meinung). Muhammad ﷺ nie als Figur, nur Licht oder die Sicht der anderen. Schlachten ohne Blut.

## Aufbau
- `app/inhalt.js`: alle Inhalte (window.INHALT: CH Kapitel, EMB Embleme, LEX, QZ, PERS, LIB, HAD, DE, DAY, FILMS, DIFF, BELEG, SERIE). SERIE = Filmserie mit Links, Fassung und Terminen.
- `app/index.html`: die App (Quelle).
- `docs/`: gebaute Web-App, wird veröffentlicht. Nie von Hand ändern, immer neu bauen.
- `arbeit/film/`: Filme und Clips, Szenen, Texte und Zeiten getrennt nach Sprache (README.md dort lesen). Pflicht: nach jedem Schritt zwischenspeichern, Film und Clip immer auch ohne Stimme und ohne Schrift sichern, damit andere Sprachen möglich bleiben.
- `tools/`: Werkzeuge. `arbeit/`: Rohtexte (roman/*.txt) und neue Kapitel (neu/*.json).

## Werkzeuge (im Projektordner aufrufen)
- `node tools/check.js`: Datenprüfung, muss „Keine Datenfehler“ melden.
- `node tools/ch.js <id>`: Kapitel mit Absatznummern anzeigen.
- `python3 tools/setstory.py <id> <datei>`: Kapiteltext ersetzen (Blöcke durch Leerzeilen; „## “ = Überschrift; „@@n“ = alten Absatz n behalten).
- `python3 tools/setitems.py <json>`, `python3 tools/fix.py <json>`: kleine Änderungen.
- `python3 tools/newch.py <meta.json>`: neues Kapitel einfügen.
- `python3 tools/smoke.py`: alle Kapitel im Browser testen (Playwright).
- `python3 tools/film.py`: Drehbücher in Szenen und Texte zerlegen, Sprachen prüfen, Untertitel bauen.
- Bauen: `python3 tools/standalone.py && python3 tools/pwa.py`

## Veröffentlichen
1. check.js und smoke.py ohne Fehler.
2. Bauen, dann committen und pushen.
3. Live über GitHub Pages (Ordner docs) und, falls verknüpft, Netlify (netlify.toml veröffentlicht docs).
4. Falls in der Sitzung ein Claude-Artefakt „Zakiya“ verfügbar ist: app/index.html, app/inhalt.js und app/thumb.jpg dort ebenfalls aktualisieren.
