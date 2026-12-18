# Deutsche Sprachausgabe für die Rotation LED Uhr EC1838B (DS1302)

Der beliebte Lötbausatz [„Rotation LED Uhr DS1302“](https://www.roboter-bausatz.de/p/bausatz-rotation-led-uhr-ds1302) (Platine **EC1838B**) kann die Uhrzeit und Temperatur ansagen, ab Werk aber nur auf Chinesisch oder Englisch. Hier steht, wie die Uhr Deutsch spricht.

<p align="center">
  <img src="bilder/uhrzeit.jpg" width="45%" alt="Rotation LED Uhr zeigt 5:16 Uhr">
  <img src="bilder/temperatur.jpg" width="45%" alt="Rotation LED Uhr zeigt die Temperatur">
</p>

## So klingt es

🔊 **[Hörprobe anhören (MP3)](beispiel/hoerprobe.mp3)** · [als Video (MP4)](beispiel/hoerprobe.mp4)

Die Hörprobe ist genau so zusammengesetzt, wie die Uhr die Wörter abspielt.

| Uhrzeit | Ab Werk (Englisch) | Nach dem Umbau |
|---|---|---|
| 20:53 | „The time is twenty fifty three“ | „Die Zeit ist zwanzig Uhr dreiundfünfzig“ |
| 1:00 | „The time is one o'clock“ | „Die Zeit ist ein Uhr“ |
| 21:41 | „… twenty one … forty one“ | „… einundzwanzig Uhr einundvierzig“ |
| 21 °C | „The temperature is twenty one degrees Celsius“ | „Die Temperatur ist einundzwanzig Grad Celsius“ |

Nur deutsche Wörter einzuspielen reicht nicht: Die Firmware setzt Zahlen in englischer Reihenfolge zusammen („fünfzig drei“ statt „dreiundfünfzig“). Deshalb wird auch die Firmware angepasst.

## Was in diesem Repository liegt

| Datei | Zweck |
|---|---|
| `sprachdateien/02/` | die 39 deutschen Sprachdateien, fertig für die Uhr |
| `tools/firmware_patch.py` | macht aus der Original-Firmware die deutsche Firmware |
| `beispiel/` | Hörprobe als MP3 und MP4 |
| `docs/TECHNIK.md` | technische Details zum Umbau |

Die Original-Firmware gehört dem Hersteller und ist **nicht** enthalten. Du lädst sie selbst herunter (siehe unten), das Skript baut daraus die deutsche Fassung.

## Was du brauchst

- die fertig aufgebaute Uhr (Version **EC1838B**, steht auf der Platine), zum Beispiel der [Bausatz von roboter-bausatz.de](https://www.roboter-bausatz.de/p/bausatz-rotation-led-uhr-ds1302)
- ein **USB-Datenkabel** (reine Ladekabel funktionieren nicht)
- einen PC mit [Python 3](https://www.python.org/downloads/) (unter Windows beim Installieren „Add Python to PATH“ anhaken). Weitere Pakete sind nicht nötig.
- ein Programm zum Entpacken von RAR-Dateien, zum Beispiel [7-Zip](https://www.7-zip.org/)
- dieses Repository: oben auf **Code › Download ZIP** klicken und entpacken

## Anleitung

### 1. Originale sichern

1. **Mode**-Taste gedrückt halten und dabei das USB-Kabel am PC anstecken.
2. Im Display steht „a0001“, am PC erscheint ein USB-Laufwerk.
3. Die Ordner **01**, **02** und **03** in einen Ordner auf dem PC kopieren, zum Beispiel `Uhr-Sicherung`. Das ist deine Sicherung, bitte aufheben.

> Bietet Windows an, das Laufwerk zu formatieren: abbrechen, solange du keine Sicherung hast.

### 2. Original-Firmware herunterladen

1. Die [Banggood-Seite des Bausatzes](https://uk.banggood.com/Geekcreit-Fourth-Generation-DIY-EC1838B-DS1302-Light-Control-Rotation-LED-Electronic-Clock-Kit-Music-Alarm-Clock-With-Housing-p-1380037.html) öffnen und zum Abschnitt **Instructions** scrollen.
2. **`20241015042037EC1838B`** herunterladen (RAR-Datei).
3. Entpacken. Darin liegt `EC1838B.hex`.

Das Skript akzeptiert nur genau diese Version. Bei jeder anderen Datei bricht es ab und ändert nichts.

### 3. Deutsche Firmware erzeugen

Lege `EC1838B.hex` in den Ordner `tools` dieses Repositorys. Öffne dort die Eingabeaufforderung (im Explorer oben in die Adresszeile `cmd` tippen, Enter) und gib ein:

```
python firmware_patch.py EC1838B.hex
```

Danach liegt die deutsche Firmware im neuen Ordner `deutsch`.

### 4. Original-Firmware einspielen (Test)

Erst mit der unveränderten Firmware testen, ob das Update bei deiner Uhr klappt.

1. Uhr wieder mit gedrückter **Mode**-Taste anstecken.
2. Die **originale** `EC1838B.hex` direkt auf das Laufwerk kopieren, nicht in einen Unterordner.
3. Laufwerk auswerfen, Uhr ab- und ohne Taste wieder anstecken. Sie spielt das Update ein.
4. **Während des Updates den Strom nicht trennen.**
5. Prüfen, ob Uhrzeit, Tasten, LEDs, Temperatur und Ansage funktionieren. Wenn nicht: hier aufhören.

### 5. Deutsche Firmware einspielen

Genauso wie in Schritt 4, aber mit der `EC1838B.hex` aus dem Ordner `deutsch`.

### 6. Deutsche Sprachdateien einspielen

1. Uhr mit gedrückter **Mode**-Taste anstecken.
2. In einer **Kopie** deiner Sicherung den Ordner `02` durch den Ordner `sprachdateien/02` aus diesem Repository ersetzen.
3. Das Laufwerk der Uhr formatieren (Rechtsklick › Formatieren, Standardwerte lassen).
4. Die Ordner `01`, `02` und `03` auf das Laufwerk kopieren.
5. Auswerfen und die Uhr neu starten.

**Firmware und Sprachdateien gehören zusammen.** Nur eines von beiden ergibt eine falsche Ansage.

### 7. Sprache einstellen

1. **Mode** 3 Sekunden halten.
2. **Mode** 4-mal kurz drücken, bis „05“ erscheint.
3. Mit **Plus** auf **„En“** stellen.

„En“ ist ab jetzt Deutsch. Chinesisch („Cn“) funktioniert unverändert.

## Zurück zum Original

Die originale `EC1838B.hex` wie in Schritt 4 einspielen und die gesicherten Ordner 01, 02, 03 zurückkopieren (Laufwerk vorher formatieren).

## Hinweise

- Getestet mit einer Uhr EC1838B und der Firmware `20241015042037EC1838B`. Die ältere Firmware `20231126195207EC1838B` wird nicht unterstützt.
- Die Ansage setzt einzelne Wörter zusammen, kleine Pausen zwischen den Wörtern sind normal.
- Nutzung auf eigenes Risiko. Laut Hersteller kann eine fehlerhafte Firmware dazu führen, dass die Uhr neu programmiert werden muss.

## Danke

- Die deutschen Sprachdateien wurden mit [ElevenLabs](https://elevenlabs.io) erzeugt (Stimme „Mia“).
- Die Uhr und die Original-Firmware stammen vom Hersteller 小钊电子 (dk3chao). Dieses Projekt ist ein privater Umbau und steht in keiner Verbindung zum Hersteller oder zu den Händlern.
