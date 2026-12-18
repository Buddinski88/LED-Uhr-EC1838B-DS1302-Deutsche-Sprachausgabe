# Technische Details

## Sprachdateien (Ordner 02)

WAV, PCM unsigned 8 Bit, Mono, 11025 Hz. Die Firmware greift über die ersten beiden Ziffern im Dateinamen auf die Dateien zu.

| Nr. | Original (Englisch) | Deutsch (`sprachdateien/02`) |
|---|---|---|
| 00–20 | zero … twenty | null … zwanzig |
| 21–27 | thirty … ninety | dreißig … neunzig |
| 28 | hundred | hundert |
| 29 | the time is | Die Zeit ist |
| 30 | „o“ (wie in „eight o five“) | **ein** (für „ein Uhr“, „einundzwanzig“) |
| 31 | o'clock | Uhr |
| 32 / 33 | AM / PM | vormittags / nachmittags |
| 34 | and | und |
| 35 | the temperature is | Die Temperatur ist |
| 36 / 37 | degrees Celsius / Fahrenheit | Grad Celsius / Grad Fahrenheit |
| 38 | minus | minus |

Die deutschen Wörter wurden mit ElevenLabs als eine Aufnahme erzeugt, in Einzelwörter geschnitten, in der Lautstärke angeglichen und ins Format der Uhr gebracht.

## Firmware

- Mikrocontroller der 8051-Familie, Firmware `EC1838B.hex` (Intel-Hex, 21324 Byte Code).
- Erwartetes Original: SHA-256 des Code-Abbilds
  `bd7ba8893f31efbf8f2537c70bee80375162169930338ce896f203152ec62b58`.
- Die Uhr baut für jede Ansage eine Abspielliste aus Paaren (Ordner, Datei) ab idata `0x71`; der Zähler liegt in `0x68`.

### Geänderte Stellen (226 Byte)

| Adresse | Inhalt |
|---|---|
| `0x13F9`–`0x146B` | englische Zeitansage: jetzt „Die Zeit ist · Stunde · Uhr · Minute (· vormittags/nachmittags)“ |
| `0x1A06`–`0x1A74` | englische Zahlen ab 21: jetzt Einer · „und“ · Zehner, 1 als „ein“ |
| `0x2208`–`0x2209` | Temperaturansage nutzt die neue Zahlenroutine („einundzwanzig Grad“) |

Der chinesische Zweig bleibt unverändert.

### Prüfung

Die geänderte Firmware wurde in einem 8051-Emulator für alle 1440 Uhrzeiten (12- und 24-Stunden-Modus) und Temperaturen von −40 bis 127 Grad in Celsius und Fahrenheit durchlaufen. Die Wortfolge stimmte in jedem Fall, die chinesische Ausgabe war identisch mit dem Original. Danach wurde sie auf einer echten Uhr getestet.
