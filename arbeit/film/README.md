# Filme: alles getrennt gespeichert

Ziel: Jede Folge und jeder Clip kann später in anderen Sprachen erscheinen, ohne neue Bilder zu bezahlen.
Darum liegt alles getrennt: Szenen (ohne Sprache), Texte (pro Sprache), Zeiten und Mediendateien.

## Ein Ordner pro Folge
| Datei | Inhalt | Sprache |
|---|---|---|
| `drehbuch.de.txt` | Drehbuch zum Schreiben: Text, Bild, Ton, Quelle | deutsch |
| `szenen.json` | Szenen mit Bild, Ton, Quelle, Zeiten und Satznummern, dazu die Satzliste für den Clip | keine |
| `text/<sprache>.json` | Titel, Sätze nach Nummer (z. B. `3.02`), Aufhänger für den Clip | je Sprache |
| `zeiten.json` | Start und Ende jedes Satzes in Film und Clip (erst nach dem Schnitt) | keine |
| `einstellungen.json` | jede Einstellung mit Bilddatei, Kamerafahrt und Effekten (erst nach dem Schnitt) | keine |
| `untertitel/` | fertige Untertitel (SRT) | je Sprache |

Folge 1 ist fertig, dort gibt es alle Dateien. `drehbuch.de.txt` fehlt dort, weil der Text direkt aus dem fertigen Film kommt.

## Mehrere Kurzclips pro Folge (Wunsch des Nutzers vom 26.12.2026)
Aus jedem fertigen Film werden mehrere Clips (18 bis 31 Sekunden) mit eigenem Hook. Vorlage: `01-adam/clips/`.
- `clips.py`: Hook, Satznummern, Bilder, Quellen und Geräusche je Clip. `bau.py`: `plan`, `check` (Bildübersicht), `ton`, `voll`.
- Braucht einen Bauordner mit `panels/` (3_Bilder), `clips/` (4_Animationen), `voice/`, `sfx/`, `depth/`, `fonts/`, dazu `engine9.py`, `plan.py`, `post.py`, `asr.json` (liegen im ZIP, Link in `szenen.json` unter `kurzclips`).
- Hook ab dem ersten Bild, Quelle klein im Bild, Ende 3 Sekunden mit Quellen und KI-Hinweis, -14 LUFS.

## Name und Datum
`marke.json` enthält den Namen der Reihe und das Datum für Titel, Abspann und Clip-Ende. In den Texten stehen dafür Platzhalter wie `{name}`. Änderung = nur die Schrift-Szenen neu rendern, keine Credits.
Jeder Clip endet mit: Titel, `clip_wo`, App-Name (Zakiya), Serie, `clip_wann`, Quellen, KI-Hinweis.
**Bis zum Trailer (geplant 03.02.2027) kein Datum und kein Ramadan:** nicht im Clip, nicht im Kanalbanner, nicht in der App. In der App steuert das `termine:false` in `SERIE` (`app/inhalt.js`), am Tag des Trailers auf `true` stellen. Texte je Phase stehen in `marke.json` unter `clip_phasen`. Auch YouTube-Beschreibung und Schlagwörter ohne Datum und ohne „Ramadan 2027“. Film 1 hat seit 24.12.2026 einen Abspann ohne Ramadan (HD bei Higgsfield `3199d335-4cb6-4e3a-89a2-3dbd2f5cf780.mp4`). Seit 25.12.2026 liegt diese Fassung bei YouTube und die App spielt sie.

## In App und Internetseite einbauen
In `app/inhalt.js` unter `SERIE` die Folge ergänzen: `film` und `clip` mit Links (klein, hd, bild), Dauer, Größe und `stand` (Datum der Fassung), dazu die Quellen in `q`. Danach prüfen, bauen, pushen. Startseite, Filmseite, Kapitel und Suche zeigen die Folge dann von selbst. Kleine Fassung: 720p, rund 6 MB pro Minute.

## Mediendateien (zu groß für GitHub)
Pro Folge ein ZIP, Link in `szenen.json` unter `archiv`. Inhalt: Film und Clip **ohne Stimme und ohne Schrift**, Geräusche und Stimme als eigene Spuren, alle Bilder, Animationen, Bauplan, LIESMICH.txt.
Ob die Links auf Dauer halten, ist nicht zugesichert: Der Nutzer lädt jedes ZIP zusätzlich selbst herunter.

## Pflicht bei jeder neuen Folge
1. `drehbuch.de.txt` schreiben, `python3 tools/film.py bau <ordner>`, Clip-Sätze in `szenen.json`, Aufhänger in `text/de.json`, `python3 tools/film.py pruef`.
2. Schrift nie in Bilder malen lassen. Titel, Abspann und Untertitel erst beim Schnitt darüberlegen.
3. Nach Bildern, Animation, Stimme und Schnitt jeweils zwischenspeichern (ZIP hochladen), nicht erst am Ende. Die Arbeitsumgebung löscht Dateien nach etwa 24 Stunden.
4. Am Ende speichern: Film und Clip ohne Schrift, Geräusche und Stimme getrennt, `zeiten.json`, `einstellungen.json`, Untertitel, ZIP-Link.

## Neue Sprache
1. `text/de.json` nach `text/<sprache>.json` übersetzen, Nummern gleich lassen. Koranverse nach einer anerkannten Übersetzung in dieser Sprache, Hadithe nach sunnah.com. Von einem Muttersprachler mit Islamwissen prüfen lassen.
2. `python3 tools/film.py pruef` meldet fehlende Sätze, `python3 tools/film.py srt <ordner> <sprache>` baut die Untertitel für Film und Clip.
3. Stimme aufnehmen. Regeln wie im Deutschen: keine Stimme für Propheten, keine KI-Koranrezitation.
4. Passt die Stimme in die alten Zeiten: Film ohne Schrift + Geräusche + neue Stimme zusammenlegen. Ist sie länger: mit dem Bauplan neu bauen, die Bilder passen sich an die Stimme an. Beides kostet nur die neue Stimme.
5. Geräusche für eine neue Fassung neu laden (Lizenz pro Video).

## Fester Speicherort: YouTube (seit 24.12.2026)
- **Kanal seit 25.12.2026: @zakiyaapp** (eigene Google-Mail für die App). Das private Konto @mfshaham wird nicht mehr benutzt.
- Folge 1: https://www.youtube.com/watch?v=r6makbWNIl8 (Fassung 3, Abspann ohne Ramadan, nicht gelistet). Die alten Fassungen B3XhIsj077k, 2PGxAK1Rzts (Film) und VRWs9XqH-Ts (Clip) auf @mfshaham löscht der Nutzer selbst.
- Ablauf pro Folge: HD-Datei mit vidIQ importieren, Entwurf mit Titel, Kapiteln, Quellen, KI-Hinweis und Vorschaubild anlegen, Nutzer fragt man nach Freigabe und Sichtbarkeit, veröffentlichen (kostenlos, 3 Uploads am Tag). Dann in `app/inhalt.js` bei der Folge `film.yt` eintragen und mit `arbeit/kanal/karte.py` das Titelbild `app/film-<nr>.jpg` bauen.
- Die App zeigt `film.yt` als YouTube-Spieler, erst nach dem Antippen geladen. `klein` und `hd` (Higgsfield) sind nur noch Reserve.
- Clip zu Folge 1: neue Fassung vom 24.12.2026 mit „dir“ und Ende ohne Datum. https://www.youtube.com/watch?v=-lm3ZVJY23k (nicht gelistet, seit 25.12.2026), HD auch bei Higgsfield `867c1883-1ad6-4d72-bd8f-23ecbb1417e2.mp4`. Die alte Fassung https://www.youtube.com/watch?v=VRWs9XqH-Ts („euch“, Datum am Ende) nicht mehr verwenden. Clips bekommen `clip.yt` und das Titelbild `app/clip-<nr>.jpg` aus `arbeit/kanal/karte_hoch.py`.
- Lernfilme: Sobald eine Folge mit `film` eingetragen ist, blendet die App den alten Lernfilm zum selben Kapitel von selbst aus (Wunsch des Nutzers vom 24.12.2026: Filme ersetzen die Lernfilme). Die Daten bleiben in `FILMS`.

## Mehrere Sprachen auf YouTube
- Ein Video, mehrere Tonspuren: YouTube Studio am Computer, „Sprachen“, Tonspur als reine Audiodatei hochladen, etwa so lang wie das Video. Braucht „Erweiterte Funktionen“ im Kanal. Geht nicht über vidIQ.
- Untertitel: je Sprache eine SRT-Datei aus `untertitel/` in YouTube Studio hochladen.
- Automatische Synchronisierung von YouTube auf „Manuell veröffentlichen“ stellen oder abschalten, weil sie Koranverse ungeprüft übersetzt und nicht bearbeitet werden kann.
- Neue Sprache: `text/<sprache>.json` übersetzen, prüfen lassen, Stimme erzeugen (etwa 2,5 Credits pro Minute), mit den vorhandenen Geräuschen mischen, Tonspur in Länge des Films ausgeben.
- Stand 24.12.2026: Deutsche und englische Untertitel für Folge 1 sind fertig (`01-adam/untertitel/`), noch nicht bei YouTube hochgeladen und noch nicht von einem Kenner geprüft. Englischer Serienname: „Traces of Light“. Weitere Sprachen hat der Nutzer auf später verschoben, nicht von selbst weitermachen.

## „Stimmt das?“ in jedem Film (Wunsch des Nutzers vom 24.12.2026)
- Kurz vor der Lehre und der Vorschau kommt eine eigene Szene „Stimmt das?“ (25 bis 50 Sekunden): 1 bis 3 bekannte Behauptungen zur Folge, ehrlich eingeordnet (stimmt, halb wahr, Bibel, schwach oder erfunden, Volksmund).
- Wiederkehrendes Bild: altes offenes Buch im Lampenlicht, goldener Funke. Der Stempel mit dem Urteil kommt beim Schnitt dazu, nie aus der KI. Das Grundbild kann für alle Folgen gleich bleiben (spart Credits).
- Die passenden Behauptungen stehen geprüft in `app/inhalt.js` unter `STIMMT` (nach Kapitel). Neue immer zuerst dort prüfen und eintragen, dann ins Drehbuch.
- Drin in den Drehbüchern: Folge 2 (Streit um eine Frau, Hawwa und die Rippe), 3 (Ararat, Name des Sohnes), 4 (Gecko, Namrud), 5 (Ismail oder Ishaq).
- Folge 1 hat die Szene noch nicht. Vorschlag für später, zwischen „Die Reue“ und „Die Erde“, etwa 1,2 Credits: „Stimmt das? Viele denken: Es war ein Apfel. Doch den nennt weder der Koran noch die Bibel. Und war Hawwa schuld? In der Bibel isst sie zuerst. Der Koran sagt: Der Satan flüsterte beiden zu. Beide aßen. Und beide bereuten.“ Erst nach Freigabe des Nutzers, danach neuer Upload und neue Zeiten.

## Prüfung am 24.12.2026 (alle fünf Folgen gegen Koran, Hadith und Ibn Kathir)
- Erledigt am 24.12.2026: Satz 6.03 heißt in Film und Clip jetzt „Soll ich dir den Baum der Ewigkeit zeigen?“ (Koran 20:120, der Satan spricht Adam allein an). Neue Aufnahme 0,46 Credits, Bild unverändert, nur 2,8 Sekunden Ton getauscht. In der Bau-Umgebung: voice/6_neu.wav, flicken.py.
- Feinheit in Folge 1, Satz 4.14: Iblis bittet um Aufschub bis zur Auferstehung (7:14), gewährt wird er „bis zum Tag der bekannten Zeit“ (15:37–38, 38:80–81). So lassen oder bei einer neuen Aufnahme ändern in „und er bekommt Aufschub“.
- Korrigiert: Folge 2 (Koran 5:28 genauer, Hirtenstab und Schafe gestrichen, weil nur spätere Berichte), Quellenhinweise in Folge 3, 4 und 5.
