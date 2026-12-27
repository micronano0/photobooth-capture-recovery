# Photobooth Capture Recovery

## Benutzerhandbuch

Version 0.2.1
Stand: 27. Dezember 2026
Kompatibel mit Photobooth App 9.0.0

---

## 1. Einführung

Photobooth Capture Recovery ist eine Erweiterung für die
Photobooth App.

Wenn während einer Collagenaufnahme ein Kamerafehler
auftritt, muss nicht mehr die gesamte Collage verworfen
werden.

Das Plugin ermöglicht automatische Wiederholungsversuche,
die Wiederherstellung der Kamera und verschiedene
Ersatzaktionen.

Bereits erfolgreich aufgenommene Fotos bleiben erhalten.

## 2. Funktionsumfang

- Wiederherstellung fehlgeschlagener Einzelbilder
- Getrennte Einstellungen für Einzelbilder und Collagen
- Unabhängige Aktivierung beider Aufnahmearten
- Verbesserte WebSocket-LiveView-Wiederherstellung
- Automatische Migration bisheriger Einstellungen

- Automatische Wiederholung fehlgeschlagener Aufnahmen
- Einstellbare Anzahl der Wiederholungsversuche
- Einstellbare Wartezeit zwischen den Versuchen
- Automatische Kamerawiederherstellung
- Verwendung des vorherigen Fotos
- Verwendung eines individuellen Ersatzbildes
- Freilassen eines Fotofeldes
- Manueller Dialog zur Fehlerbehandlung
- Individuell konfigurierbare Benachrichtigungen
- Deutsche und englische Benutzeroberfläche
- Integration mit Photobooth Live Collage Preview

## 3. Voraussetzungen

- Photobooth App 9.0.0
- Linux
- Installation der Photobooth App mittels pipx
- systemd-Benutzerdienst photobooth-app.service
- Git
- gPhoto2 oder Picamera2 als Aufnahme-Backend

Falls Git noch nicht installiert ist:

```bash
sudo apt install git
```

Andere Photobooth-Versionen werden von dieser
Plugin-Version nicht unterstützt.

## 4. Installation

### 4.1 Vorbereitung

Das Release-Archiv herunterladen und entpacken.

Ein Terminal im entpackten Verzeichnis öffnen.

Während der Installation darf keine Fotosession laufen.

### 4.2 Kompatibilitätsprüfung

Optional kann zunächst ein Trockenlauf durchgeführt werden:

```bash
bash install.sh --dry-run
```

Dabei werden die erforderlichen Änderungen vorbereitet,
aber keine Dateien der Photobooth-Installation verändert.

### 4.3 Installation durchführen

```bash
bash install.sh
```

Der Installer darf nicht mit sudo gestartet werden.

Er erkennt die Photobooth-Installation automatisch,
sichert die betroffenen Originaldateien, installiert das
Plugin und startet Photobooth neu.

Das Plugin ist bei einer Neuinstallation standardmäßig
deaktiviert.

### 4.4 Browser-Cache

Nach der Installation muss der Browser-Cache geleert werden.

Bei einem Kiosk-System empfiehlt sich ein vollständiger
Neustart des Browsers nach der Cache-Bereinigung.

Ein normaler Neustart der Photobooth App reicht unter
Umständen nicht aus, da der Browser ältere
JavaScript-Dateien zwischenspeichern kann.

## 5. Konfiguration

Die Administrationsoberfläche der Photobooth App öffnen.

Beispiel:

http://localhost:8000/#/admin

Den Bereich Capture Recovery auswählen.

### 5.1 Allgemeine Einstellungen

| Einstellung | Standard |
| --- | --- |
| Plugin aktiviert | Nein |

Nach dem Aktivieren des Plugins die Einstellungen speichern.

### 5.2 Einzelbild und Collage

Die Administration besteht aus vier Bereichen:

- Allgemein
- Einzelbild
- Collage
- Benachrichtigungen

Der Hauptschalter unter Allgemein muss aktiviert sein.
Zusaetzlich muss die gewünschte Aufnahmeart aktiviert sein.

Bei einer Neuinstallation ist der Hauptschalter deaktiviert.
Einzelbild-Recovery ist standardmäßig deaktiviert,
Collagen-Recovery standardmäßig aktiviert.

Beide Aufnahmearten besitzen eigene Einstellungen für
Wiederholungsversuche, Wartezeit, Benachrichtigungen
und Ersatzstrategie.

### 5.3 Wiederholungsversuche

| Einstellung | Standard | Wertebereich |
| --- | --- | --- |
| Automatische Wiederholungen | 2 | 0 bis 10 |
| Wartezeit | 2 Sekunden | 0 bis 30 Sekunden |
| Benachrichtigungen anzeigen | Ja | Ja / Nein |

Die Anzahl der Wiederholungen bezeichnet zusätzliche
Versuche nach der ursprünglich fehlgeschlagenen Aufnahme.

Bei zwei Wiederholungen sind somit bis zu drei
Aufnahmeversuche pro Fotofeld möglich.

Bei null Wiederholungen wird unmittelbar die
konfigurierte Ersatzaktion verwendet.

Aus Sicherheitsgründen kann ein automatischer
Wiederholungsversuch unterbleiben, wenn der Zustand
der Kamera keine sichere Wiederholung erlaubt.

## 6. Ersatzaktionen

### Einzelbild

Nach Ausschöpfen der automatischen Wiederholungen
stehen zwei Ersatzstrategien zur Verfügung:

- Manuell: Dialog mit Wiederholen und Abbrechen.
- Abbrechen: Fotosession automatisch beenden.

Einzelbilder können nicht übersprungen oder durch
Ersatzbilder beziehungsweise vorherige Fotos ersetzt werden.

Bei manueller Wiederholung wird der Wiederholungszähler
zurueckgesetzt.

### Collage

Die folgenden bisherigen Ersatzstrategien gelten
ausschließlich für Collagen.

Wenn keine weiteren automatischen Wiederholungen möglich
sind, wird die konfigurierte Ersatzaktion angewendet.

### 6.1 Ersatzbild

Ein zuvor ausgewähltes Bild wird anstelle des
fehlgeschlagenen Fotos in die Collage eingefügt.

Das Ersatzbild muss in der Photobooth-Dateiauswahl
verfügbar sein.

Ist kein gültiges Ersatzbild vorhanden, bleibt das
Fotofeld leer.

### 6.2 Vorheriges Foto

Das zuletzt erfolgreich aufgenommene Foto wird erneut
verwendet.

Das ursprüngliche Foto bleibt erhalten.

Schlägt bereits die erste Aufnahme fehl und ist noch
kein vorheriges Foto vorhanden, bleibt das Fotofeld leer.

### 6.3 Fotofeld leer lassen

Das fehlgeschlagene Fotofeld wird übersprungen.

Die darunterliegenden Gestaltungselemente der Collage
bleiben entsprechend der Vorlage sichtbar.

Die übrigen Aufnahmen werden fortgesetzt.

### 6.4 Manuelle Fehlerbehandlung

Ein Dialog mit drei Auswahlmöglichkeiten wird angezeigt:

- Wiederholen
- Überspringen
- Abbrechen

Wiederholen startet einen neuen Aufnahmeversuch mit
zurückgesetztem Wiederholungszähler.

Überspringen lässt das betroffene Fotofeld leer.

Abbrechen beendet die aktuelle Collagensession.

Dies ist die Standardeinstellung für die Ersatzaktion.

### 6.5 Abbrechen

Die aktuelle Collagensession wird beendet, wenn keine
weiteren automatischen Wiederholungen möglich sind.

## 7. Benachrichtigungen

Die Anzeige von Benachrichtigungen kann für Einzelbilder
und Collagen getrennt aktiviert werden.
Die individuellen Meldungstexte werden gemeinsam verwendet.

Für verschiedene Ereignisse können individuelle
Meldungstexte hinterlegt werden.

| Ereignis | Bedeutung |
| --- | --- |
| Wiederholung | Aufnahme wird wiederholt |
| Vorheriges Foto | Vorheriges Foto wird verwendet |
| Ersatzbild | Ersatzbild wird verwendet |
| Leeres Fotofeld | Fotofeld bleibt leer |
| Kamerawiederherstellung | Kamera wird vorbereitet |
| Manuelle Wiederholung | Benutzerentscheidung erforderlich |
| Abbruch | Fotosession wird abgebrochen |

Für jeden Meldungstext stehen drei Möglichkeiten zur Verfügung:

- Automatischer Standardtext in der jeweiligen Sprache
- Individuell eingegebener Meldungstext
- Leerer Text zum Deaktivieren der betreffenden Meldung

Über die Rücksetzfunktion kann der automatische
Standardtext wiederhergestellt werden.

Der manuelle Entscheidungsdialog bleibt auch dann
erforderlich, wenn seine zusätzliche Meldung deaktiviert ist.

## 8. Konfigurationsbeispiele

### 8.1 Unbeaufsichtigte Veranstaltung

- Automatische Wiederholungen: 2
- Wartezeit: 2 Sekunden
- Ersatzaktion: Vorheriges Foto
- Benachrichtigungen: Aktiviert

Ziel: Möglichst viele Collagen ohne Benutzereingriff
fertigstellen.

### 8.2 Individuelles Ersatzbild

- Automatische Wiederholungen: 2
- Wartezeit: 2 Sekunden
- Ersatzaktion: Ersatzbild
- Ersatzbild: Veranstaltungslogo oder Hinweismotiv

Ziel: Ein bewusst gestalteter Ersatz für fehlende Fotos.

### 8.3 Maximale Benutzerkontrolle

- Automatische Wiederholungen: 1
- Wartezeit: 2 Sekunden
- Ersatzaktion: Manuell

Ziel: Der Benutzer entscheidet selbst, ob eine Aufnahme
wiederholt oder übersprungen werden soll.

### 8.4 Keine automatischen Wiederholungen

- Automatische Wiederholungen: 0
- Ersatzaktion: Fotofeld leer lassen

Ziel: Die Collage möglichst schnell fortsetzen.

## 9. Kamerawiederherstellung

Das Plugin kann bei unterstützten Kameras versuchen,
nach einem Aufnahmefehler wieder einen betriebsbereiten
Kamerazustand herzustellen.

Dabei wird geprüft, ob vorherige Aufnahmevorgänge
abgeschlossen sind und die Kamera wieder bereit ist.

Wird eine USB-Kamera getrennt, muss sie erneut
angeschlossen beziehungsweise eingeschaltet werden.

Die Wiederherstellung ist abhängig von der Kamera,
dem Treiber und der Art des Fehlers.

Eine dauerhaft getrennte oder defekte Kamera kann
durch das Plugin nicht repariert werden.

Bei der getesteten Canon EOS 1000D wurden nach einer
USB-Wiederverbindung gelegentlich zusätzliche mechanische
Kamerabewegungen beobachtet.

### 9.1 LiveView-Wiederherstellung

Waehrend einer erkannten Kamera-Wiederherstellung
wartet die WebSocket-LiveView zusätzlich auf neue Bilder.

Die zusätzliche Wartezeit beträgt nominell 15 Sekunden.
Ein laufender Frame-Abruf kann diese Zeit verlängern.

Bei erfolgreicher Wiederherstellung soll die ursprüngliche
rote LiveView-Fehlermeldung ausbleiben.

Bei anhaltendem Kamerafehler bleibt die ursprüngliche
Fehlerbehandlung vorgesehen.

## 10. Live Collage Preview

Capture Recovery unterstützt das Plugin
Photobooth Live Collage Preview.

Projekt:

https://github.com/micronano0/photobooth-live-collage-preview

Empfohlene Installationsreihenfolge:

1. Live Collage Preview installieren.
2. Capture Recovery installieren.

Capture Recovery erkennt eine vorhandene Installation
von Live Collage Preview automatisch und ergänzt die
notwendige Kompatibilitätsanpassung.

Die Vorschau kann dadurch auch wiederverwendete Fotos,
Ersatzbilder und leere Fotofelder darstellen.

Vor einer Aktualisierung oder Deinstallation von
Live Collage Preview zuerst Capture Recovery deinstallieren.

## 11. Deinstallation

Im entpackten Release-Verzeichnis ausführen:

```bash
bash uninstall.sh
```

Die ursprünglichen Photobooth-Dateien werden
wiederhergestellt.

Die Plugin-Konfiguration und die Sicherungen bleiben
erhalten.

Photobooth wird automatisch neu gestartet.

Anschließend den Browser-Cache leeren.

## 12. Aktualisierung

### Capture Recovery aktualisieren

Zuerst die bisherige Plugin-Version mit ihrem eigenen
Deinstallationsskript entfernen.

Anschließend Version 0.2.1 installieren.

Die bisherigen Collagen-Einstellungen werden automatisch
in die neue Konfigurationsstruktur übernommen.

Vor einem Downgrade die Konfiguration separat sichern.
Ältere Versionen können neue Einstellungen beim
Speichern verwerfen.

### Photobooth aktualisieren

Vor einer Aktualisierung der Photobooth App:

1. Capture Recovery deinstallieren.
2. Photobooth aktualisieren.
3. Kompatibilität der neuen Version prüfen.
4. Eine passende Capture-Recovery-Version installieren.

Diese Plugin-Version darf nicht auf einer anderen
Photobooth-Version installiert werden.

## 13. Fehlerbehebung

### Plugin erscheint nicht im Adminbereich

- Browser-Cache leeren.
- Browser neu starten.
- Status des Photobooth-Dienstes prüfen.

```bash
systemctl --user status photobooth-app.service
```

### Plugin reagiert nicht auf Aufnahmefehler

- Prüfen, ob das Plugin aktiviert ist.
- Prüfen, ob die jeweilige Aufnahmeart aktiviert ist.
- Kamera-Backend überprüfen.
- Einstellungen speichern.

### Kamerawiederherstellung schlägt fehl

- Stromversorgung der Kamera überprüfen.
- USB-Verbindung überprüfen.
- Kamera erneut einschalten.
- Prüfen, ob das Betriebssystem die Kamera erkennt.

Bei einer USB-Kamera:

```bash
lsusb
```

Falls die Kamera nicht wieder verfügbar wird, kann ein
Neustart von Photobooth erforderlich sein.

```bash
systemctl --user restart photobooth-app.service
```

### Installer meldet einen Konflikt

Der Installer kann die Installation verweigern, wenn
lokale Änderungen nicht eindeutig mit den erforderlichen
Plugin-Änderungen zusammengeführt werden können.

In diesem Fall keine Dateien manuell überschreiben.

Die Fehlermeldung für eine Kompatibilitätsprüfung
aufbewahren.

### Protokolle prüfen

```bash
journalctl --user -u photobooth-app.service -n 100 --no-pager
```

Falls kein systemd-Journal verfügbar ist, befinden sich
die Photobooth-Protokolle üblicherweise im log-Verzeichnis
des Photobooth-Datenverzeichnisses.

## 14. Sicherungen und Konfiguration

Die Sicherungen des Installers befinden sich unter:

```text
<Photobooth-Datenverzeichnis>/plugin-backups/photoboothcapturerecovery/
```

Die Plugin-Konfiguration befindet sich unter:

```text
<Photobooth-Datenverzeichnis>/config/photoboothcapturerecovery.json
```

Sicherungen und Konfiguration werden bei der
Deinstallation nicht gelöscht.

## 15. Getestete Systeme

Version 0.1.1 wurde auf einer unveränderten, direkt von PyPI
installierten Photobooth App 9.0.0 erfolgreich geprüft.

- 117 automatisierte Tests erfolgreich.
- Alle 10 praktischen Funktionstests erfolgreich.
- Installation, Deinstallation und Wiederinstallation erfolgreich.
- Alle neun Originaldateien nach der Deinstallation
  bytegenau wiederhergestellt.
- Plugin-Konfiguration bei der Deinstallation erhalten.
- Einzelbilder und Collagen bei deaktiviertem Plugin geprüft.
- Automatische Wiederholungsversuche, leere Fotofelder
  und manuelle Fehlerbehandlung erfolgreich getestet.
- Keine zusätzlichen Plugins erforderlich.

| Umgebung | Validierung |
| --- | --- |
| Debian x86-64, Python 3.11, Canon EOS 1000D | Originalinstallation, Version 0.1.1 |
| Debian x86-64, Python 3.11 | Angepasste Installation, Version 0.1.0 |
| Raspberry Pi 4, Debian ARM64, Python 3.13 | Angepasste Installation, Version 0.1.0 |

Der vollständige Installationszyklus des Release-Pakets
0.1.0 wurde auf beiden Plattformen erfolgreich geprüft.

Version 0.1.1 behält die bisherigen Kompatibilitätspatches bei.
Der Originalsystem-Test erfolgte in einer getrennten
Installation mit einem auf den Testdienst umgeleiteten Installer.

Andere Kameramodelle und Systemumgebungen sollten
vor dem produktiven Einsatz separat getestet werden.

## 16. Einschränkungen

- Ausschließlich Photobooth App 9.0.0
- Fehlerbehandlung für Einzelbilder und Collagen
- Andere Kamera-Backends wurden nicht validiert
- Kamerawiederherstellung ist hardwareabhängig
- Lokale Änderungen können Kompatibilitätskonflikte verursachen

Vor dem Einsatz bei einer wichtigen Veranstaltung
sollte das Plugin mit der eigenen Hardware getestet werden.

## 17. Lizenz

MIT-Lizenz.

Photobooth Capture Recovery ist eine unabhängige
Community-Erweiterung für die Photobooth App.



---

## 18. Validierung der Version 0.2.0

Getestet auf Debian x86-64, Python 3.11,
Photobooth App 9.0.0 und Canon EOS 1000D.

- 12 automatisierte Einzelbild-Regressionstests bestanden.
- Automatische Wiederholung praktisch erfolgreich getestet.
- Manuelle Wiederholung und Abbruch erfolgreich getestet.
- Automatischer Abbruch erfolgreich getestet.
- Konfigurationsmigration und unabhängige Einstellungen
  durch technische Tests geprüft.
- Python- und JavaScript-Syntax erfolgreich geprüft.
- LiveView-Wiederherstellung praktisch bestätigt.
- Installation und Deinstallation im Testsystem geprüft.

Die Testergebnisse in Kapitel 15 beziehen sich auf
frühere Plugin-Versionen.

### Verbleibende Testeinschränkungen

Nach den letzten Konfigurations- und LiveView-Änderungen
wurde kein vollständiger Collagen-Praxistest wiederholt.

Ein dauerhafter Kameraausfall wurde mit dem letzten
LiveView-Patch nicht erneut praktisch getestet.

Die Version 0.2.0 wurde noch nicht auf Raspberry Pi getestet.

Ein erzwungener Installer-Rollback wurde noch nicht
praktisch getestet.

## 19. Kiosk-Systeme

Der Installer erkennt einen zuvor aktiven Benutzerdienst
photobooth-kiosk.service und startet diesen nach dem
Neustart der Photobooth-App wieder.

War der Kiosk nicht aktiv oder ist der Dienst nicht
vorhanden, wird er nicht zusätzlich gestartet.

Andere Kiosk-Konfigurationen müssen gegebenenfalls
manuell neu gestartet werden.

Eine Browser-Cache-Bereinigung bleibt empfohlen.

---

## 20. Produktive Installation

Version 0.2.0 wurde erfolgreich auf einer angepassten
produktiven Photobooth-App-9.0.0-Installation unter
Debian x86-64 mit Python 3.11 installiert.

- Aktualisierung von Version 0.1.2 erfolgreich.
- Automatische Kiosk-Wiederherstellung bestätigt.
- Photobooth-Weboberfläche erreichbar.
- Rclone-RC-Schnittstelle weiterhin erreichbar.
- Keine fehlerhaften systemd-Dienste.

### Manuelle Browser-Cache-Bereinigung

Trotz automatischem Kiosk-Neustart kann nach einer
Aktualisierung eine manuelle Cache-Bereinigung
erforderlich sein.

Werden deutsche und englische Texte gemischt angezeigt,
den Browser-Cache manuell leeren und die Seite neu laden.

Siehe die Validierungsergebnisse von Version 0.2.1 weiter unten.

---
## Version 0.2.1 - Raspberry-Pi-Kompatibilität

Version 0.2.1 ist ein Wartungsrelease für Photobooth App 9.0.0.

### Änderungen

- Fehlende AdminConfigPage-Kompatibilitätsvariante für
  angepasste Raspberry-Pi-Installationen wieder aufgenommen.
- Bestehende Integrationen von Overlay Analyzer, Designer
  und Live Collage Preview bleiben erhalten.
- Recovery-Implementierung von Version 0.2.0 beibehalten.

### Raspberry-Pi-Validierung

Testumgebung:

- Raspberry Pi 4B, ARM64
- Debian 13.8
- Python 3.13.5
- Photobooth App 9.0.0
- GPhoto2-Kamerabackend

Erfolgreich geprüft:

- Upgrade von Capture Recovery 0.1.2 nach Deinstallation.
- Installation und Deinstallation.
- Exakte Wiederherstellung der angepassten Admin-Originaldatei.
- Neuinstallation mit unveränderten Plugin-Einstellungen.
- Konfigurationsmigration und Admin-Oberfläche.
- Normale Einzelbildaufnahme.
- Wiederherstellung nach einem echten Kamerafehler.
- Freigabe und Neuinitialisierung der Kamera.
- Automatische Wiederholung mit erfolgreicher Aufnahme.
- Nachfolgende erfolgreiche Einzelbildaufnahme.
- Alle fünf Rclone-Recovery-Dateien unverändert.
- Photobooth- und Kiosk-Dienst aktiv.
- Keine fehlerhaften Systemd-Dienste.
- JavaScript-, Python- und Shell-Syntaxprüfung auf chrimibox.

### Verbleibende Einschränkungen

- Der praktische Collagen-Regressionstest auf dem Raspberry Pi
  wurde übersprungen.
- Die Picamera2-Fehlerwiederherstellung wurde nicht validiert.
- Ein erzwungener Installer-Rollback wurde nicht getestet.
- Andere angepasste Installationen sind nicht automatisch kompatibel.

Vor der Installation von Version 0.2.1 muss eine bereits
installierte Capture-Recovery-Version deinstalliert werden.
Die Konfiguration sollte vor dem Upgrade gesichert werden.

Bei veralteten Beschriftungen in der Admin-Oberfläche
den Browser-Cache löschen und die Seite neu laden.
