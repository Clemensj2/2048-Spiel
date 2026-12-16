
# 2048 – Programmierprojekt

## Beschreibung

In diesem Projekt habe ich das Spiel 2048 mit Python programmiert. Das Spiel besteht aus einem Spielfeld mit 4 Reihen und 4 Spalten. Mit den Pfeiltasten kann man die Zahlen in alle vier Richtungen verschieben. Treffen zwei gleiche Zahlen aufeinander, werden sie zu einer grösseren Zahl zusammengeführt.

Das Ziel ist, die Zahl 2048 zu erreichen. Das Spiel erkennt automatisch, wenn man gewonnen hat oder keine Züge mehr möglich sind.

## Voraussetzungen

Für das Spiel benötigt man:

- Python 3
- Tkinter

Tkinter wird für die grafische Oberfläche verwendet und ist normalerweise bereits bei Python enthalten. Zusätzlich wird die Datei colors.py benötigt, in der die Farben und Schriftgrössen des Spiels festgelegt sind.

Es müssen keine weiteren Bibliotheken installiert werden.

## Spiel starten

Zuerst muss der Projektordner geöffnet werden. Danach kann das Spiel über das Terminal mit folgendem Befehl gestartet werden:

```bash
python py2048-oop/2048.py
```

Unter Windows kann je nach Python-Installation auch dieser Befehl verwendet werden:

```powershell
py py2048-oop/2048.py
```

Das Spiel sollte aus dem Hauptverzeichnis gestartet werden, damit die Datei highscore.txt am richtigen Ort gefunden wird.

## Bedienung

Das Spiel wird mit den vier Pfeiltasten gesteuert:

- Pfeil nach links: Zahlen nach links verschieben
- Pfeil nach rechts: Zahlen nach rechts verschieben
- Pfeil nach oben: Zahlen nach oben verschieben
- Pfeil nach unten: Zahlen nach unten verschieben

Wenn zwei gleiche Zahlen aufeinandertreffen, werden sie zusammengeführt. Nach einem gültigen Zug erscheint eine neue Zahl (2 oder 4) auf einem freien Feld.

## Funktionen

Das Spiel enthält folgende Funktionen:

- Ein 4x4-Spielfeld mit zwei zufälligen Startzahlen.
- Zufälliges Platzieren neuer Zahlen.
- Bewegung der Zahlen in alle vier Richtungen.
- Zusammenführen gleicher Zahlen.
- Berechnung und Anzeige des Punktestands.
- Erkennen des Gewinns bei 2048.
- Erkennen des Spielendes, wenn keine Züge mehr möglich sind.
- Anzeige einer Gewinn- oder Verlustmeldung.

## Eigene Erweiterungen

### Restart-Button

Mit dem Restart-Button kann man jederzeit ein neues Spiel starten. Dabei wird das Spielfeld zurückgesetzt und der aktuelle Punktestand wieder auf 0 gesetzt. Danach erscheinen zwei neue Zahlen. Der Highscore bleibt beim Neustart erhalten.

### Highscore

Zusätzlich zum normalen Punktestand wird ein Highscore angezeigt. Dieser speichert den höchsten erreichten Punktestand. Wenn ein neuer Rekord erreicht wird, wird dieser in der Datei highscore.txt gespeichert. Beim nächsten Start des Spiels wird der gespeicherte Wert wieder geladen.

## Aufbau des Programms

Das Programm besteht aus vier Klassen:

- **Game:** Steuert das Spiel und enthält die Matrix, die Bewegungslogik und die Überprüfung des Spielendes.
- **Board:** Erstellt das Spielfeld mit den 16 Zellen.
- **Cell:** Stellt die einzelnen Zellen und deren Zahlen grafisch dar.
- **ScoreBoard:** Zeigt den aktuellen Punktestand und den Highscore an.

## Projektdateien

- `2048.py`: Hauptprogramm mit der Spiellogik.
- `colors.py`: Enthält die Farben und Schrift-Einstellungen.
- `highscore.txt`: Speichert den bisherigen Highscore.
- `README.md`: Dokumentation des Projekts.

## Tests

Ich habe verschiedene Spielsituationen getestet. Dabei habe ich insbesondere überprüft, ob die Gewinn- und Verlustprüfung richtig funktioniert.

Wenn eine Zelle den Wert 2048 erreicht, erscheint die Meldung «You Win!». Wenn das Spielfeld voll ist und keine Kombinationen mehr möglich sind, erscheint «Game Over!».

Zusätzlich habe ich die eigenen Erweiterungen mit dem Restart-Button und dem Highscore umgesetzt.
