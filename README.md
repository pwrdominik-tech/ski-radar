# Ski-Radar

Top 10 der Skigebiete fürs Wochenende und für jeden Tag, mit Schnee, Wetter, Skipass, Route, Hotels und Wochenend-Kits.

- `index.html`: die fertige Webseite (wird von GitHub Pages ausgeliefert)
- `update.py`: holt neue Wetterdaten von Open-Meteo und baut `index.html` neu (läuft täglich per GitHub Actions)
- `areas.py`, `extra.py`: Skigebiete, Preise, Orte, Pistenberichte
- `template.html`, `build.py`: Vorlage und Bauskript

Daten: Open-Meteo (Wetter), Pistenberichte Stand 3.12.2026, Natural Earth (Grenzen), Esri World Imagery (Satellitenbild), Leaflet (Karte).
