# Paperless Home

Paperless Home dokumentiert einen privaten, vollständig headless betriebenen Heimserver für zwei Personen. Papierdokumente werden per Netzwerk beim richtigen persönlichen Konto importiert, lokal per OCR durchsuchbar gemacht und mit Paperless-ngx verwaltet. Der Zugriff erfolgt über getrennte Tailscale-Identitäten und anschließend über die native Paperless-Anmeldung. Für Wartung gibt es eine separate Administration und einen lokalen SSH-Notfallzugang.

## Aktuelle Referenzinstallation

- **System und Daten:** Raspberry Pi 5 mit 8 GB RAM; Raspberry Pi OS (Legacy) Lite 64 Bit auf microSD; USB-Daten-SSD für Docker und Paperless.
- **Dokumente:** Paperless-ngx mit PostgreSQL und Valkey, zwei persönlichen Konten, separater Administration, OCR, Posteingang und gezielten Objektfreigaben.
- **Scanner:** zwei lokale SMB-Importprofile und native Paperless-Workflows. Referenzmodell laut Betreiber und Typenschild: Epson WorkForce ES-590W.
- **Zugriff und Dateien:** privates HTTPS über Tailscale Serve; zwei persönliche SMB-Laufwerke und ein gemeinsamer Austausch. Keine öffentliche Anwendungsfreigabe.
- **Sicherung:** inkrementeller Paperless-Export und verschlüsselte Restic-Snapshots auf einem zusätzlichen lokalen Laufwerk; einfache lokale Überwachung und dokumentierte Wiederherstellung.
- **Lokale KI:** [Paperless-KI](modules/paperless-ki/README.md) mit Analyse, Vorschau und bestätigtem Import; Ollama läuft auf dem Windows-Modellrechner. Ein [Helfer](modules/paperless-ki/windows/README.md) hält ihn während eines Auftrags wach.
- **Nextcloud:** Dateien, Kalender, Kontakte und Aufgaben über Tailscale; persönliche Laufwerke und Austausch verwenden dieselben Samba-Dateien. [Bedienung für Browser und Android](modules/nextcloud/BENUTZUNG.md).
- **Musik:** [Jellyfin](modules/jellyfin/README.md) nutzt eine gemeinsame Musikbibliothek auf der Daten-SSD. Windows und Nextcloud greifen auf denselben Ordner zu; die Pioneer-Wiedergabe über LAN ist bestätigt.

![Aktuelle Architektur mit Zugriffsgeräten, Tailscale, Paperless, KI, Nextcloud, Jellyfin, Scanner, Receiver und Datenträgern](docs/images/architektur-aktuell.svg)

Die Referenz verwendet Raspberry Pi OS auf Debian 12 Bookworm, Kernelserie 6.12, Paperless-ngx 3.6.2, PostgreSQL 18.7, Valkey 9.2.2, Docker 29.10.2, Compose 5.8.1, Tailscale 1.106.6, Samba 4.17.12 und Restic 0.14.0. Die Compose-Datei legt Paperless auf die genannte Version, PostgreSQL und Valkey aber nur auf ihre Hauptversion fest. Andere Hardware, Router, Betriebssystemversionen und Scanner sind Varianten und für den vollständigen Nachbau nicht abgenommen.

## Einstieg

1. **[Nachbauanleitung](docs/02-installation.md):** Voraussetzungen, System und Kernmodule in Reihenfolge; weitere Schritte für KI, Nextcloud und Jellyfin sind dort verlinkt.
2. **[Benutzeranleitung](docs/anleitung-paperless-zugang.md):** Verbindung, Scannen, Dokumente, Netzlaufwerke und Papierkorb in Alltagssprache.
3. **[Administration](docs/07-administration.md):** Status, Sicherung, Updates, Rechte und erste Schritte bei Störungen.
4. **[Backup und Wiederherstellung](docs/05-backup-und-restore.md):** Sicherungsumfang und Wiederherstellungsfälle mit ihrem jeweiligen Teststand.
5. **[Dokumente und Rechte](docs/04-dokumentenverwaltung.md):** persönliche Konten, Importregeln, Metadaten und verbleibende Grenzen.

Weitere Einzelheiten: [Host und Docker](core/README.md), [Scanner](docs/03-scanner.md), [Fernzugriff](docs/06-fernzugriff.md), [Samba-Passwortseite](modules/samba-password/README.md) und [verbindliche Architektur](docs/00-plattformarchitektur.md).

## Sicherungsumfang und Grenzen

Das lokale Backup enthält den Paperless-Export und ausgewählte Host- und Samba-Konfiguration. Die drei allgemeinen Netzlaufwerke, KI-Ergebnisse, Nextcloud-Daten und -Datenbank sowie Musik und Jellyfin-Konfiguration sind **nicht** darin enthalten. Das lokale Backup und die Netzlaufwerke liegen auf demselben physischen Laufwerk; ein gemeinsamer Defekt, Diebstahl oder eine Kompromittierung kann sie gleichzeitig betreffen. Eine unabhängige Kopie ist nicht eingerichtet und keine V1.0-Voraussetzung. Der Wiederherstellungsschlüssel muss unabhängig von den produktiven Datenträgern verfügbar bleiben.

Die Referenzinstallation ist eingerichtet und wird laut Betreiber genutzt. Frühere Tests umfassen unter anderem den SSD-Ausfall und Wiederanlauf, synthetische Scannerimporte und Zugriffstrennung sowie einen isolierten Paperless-Restore. Der Betreiber bestätigt den eingerichteten Zugang beider Personen zu den ausgewählten Zielen; die vollständige aktuelle Tailnet-Policy wurde beim letzten lesenden Abgleich nicht unabhängig eingesehen. **Ein vollständiger Neuaufbau nach der Anleitung wurde nicht durchgeführt.** Der Betreiber hat das unabhängige V1.0-Abschlussreview durchgeführt. Die [Testübersicht](tests/README.md) unterscheidet durchgeführte Prüfungen und Grenzen.

Die V1.0-Dokumentationsprüfung umfasste interne Verweise, ausgewählte Shell-Beispiele und Konfigurationsbezüge sowie eine datensparsame Musterprüfung des aktuellen Dateistands, der erreichbaren Git-Referenzen und zugänglicher Issue-Inhalte. Eine solche Suche belegt nicht das Fehlen aller vertraulichen Angaben; nicht mehr referenzierte, gegebenenfalls beim Anbieter weiterhin direkt erreichbare Objekte lassen sich damit nicht vollständig ausschließen. Vor einer späteren Veröffentlichung bleibt eine abschließende Prüfung der GitHub-Inhalte und ihrer Zugriffsmöglichkeiten erforderlich. Das Repository bleibt bis zu einer gesonderten Freigabe privat; ein V1.0-Tag ändert die Sichtbarkeit nicht.

## Projektstand und Geschichte

Die [KI-Weboberfläche](modules/paperless-ki/README.md) und die
[Windows-Komponente zum Wachhalten](modules/paperless-ki/windows/README.md)
sind Bestandteil von V1.1. Der Betreiber hat die abschließenden Fernzugriffs-,
Neustart- und Verbindungsprüfungen für [Issue #10](https://github.com/AxelFinger/paperless-home/issues/10)
bestätigt. Scanner- und Alltagstests laufen im Betrieb. Eine unabhängige
Backup-Kopie, Sicherung der allgemeinen Netzlaufwerke, ein vollständiger
Host-Neuaufbau und ein gesonderter Backup-Nachweis für KI-Ergebnisse sind keine
V1.0-Voraussetzungen.

Das separate [Nextcloud-Modul](modules/nextcloud/README.md) ergänzt Dateien,
Kalender, Kontakte und Aufgaben über das private Tailscale-Netz. Die
bestehenden Samba-Freigaben bleiben die gemeinsame Dateibasis. Hinweise für
Browser und Android stehen in der [Benutzeranleitung](modules/nextcloud/BENUTZUNG.md).
Das separate [Jellyfin-Modul](modules/jellyfin/README.md) stellt eine
gemeinsame Musikbibliothek bereit. Der Betreiber bestätigt die Pioneer-Wiedergabe
über kabelgebundenes LAN einschließlich Albumansicht sowie den zweiten
Nextcloud-Musikzugang. Die frühere WLAN-Erkennung des Receivers blieb ungeklärt;
der bestätigte Betriebsweg ist LAN. Ein Portal bleibt
zurückgestellt. Das Repository bleibt privat;
individuelle Konfigurationen, Zugangsdaten und Dokumentinhalte werden nicht
veröffentlicht. [Projektregeln](AGENTS.md).

## Lizenz

Die eigenen Projektdateien stehen unter der [MIT-Lizenz](LICENSE). Für Bestandteile mit eigener Lizenz gelten die jeweiligen Lizenzhinweise, insbesondere für [modules/samba-password](modules/samba-password/LICENSE).
