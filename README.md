# Home Server – private Plattform für selbst gehostete Dienste

Aus Paperless Home entsteht ein modularer Heimserver für zwei Personen. Ziel sind Datensouveränität, einfache Bedienung und ein sicherer, reproduzierbarer Betrieb mit möglichst wenig Eigenentwicklung.

**Status:** Konzept- und Aufbauphase. Raspberry Pi 5 (8 GB RAM), USB-SSD und Scanner sind die Referenzhardware; der Praxistest steht aus. Die vorhandene Paperless-Konfiguration und Backup-Skripte sind Entwürfe, keine freigegebene Gesamtinstallation.

## Kern und Module

| Bestandteil | Ziel |
| --- | --- |
| Basis | Raspberry Pi OS Lite 64 Bit, Docker Compose, austauschbare Hardware |
| Fernzugriff | Tailscale auf demselben Pi, selektiver Zugriff auf Heimnetzgeräte und Laufwerke |
| Identität und Sicherheit | Zentrale Benutzerverwaltung, verpflichtendes SSO und ZFA, restriktive Rechte |
| Backup und Restore | Inkrementell, dedupliziert, versioniert und praktisch wiederherstellbar |
| Paperless-ngx | Persönliches Dokumentenarchiv, Scanner, OCR und lokales Quality Gate |
| Nextcloud | Dateien, Fotos, persönliche/gemeinsame Kalender und Kontakte über offene Standards |
| Jellyfin | Private Medienbibliothek und Wiedergabe |
| Home-Portal | Gemeinsamer Einstieg auf Smartphone und PC; nur installierte und berechtigte Module |
| Monitoring | Dienstzustand, Backup-Status und Fehler; kein unnötiger Enterprise-Stack |

Kernkomponenten sind verpflichtend; Fachmodule sind unabhängig installierbar. Für das Referenzszenario sind alle genannten Fachmodule vorgesehen. Keine zusätzliche NAS oder zweiter Pi erforderlich für den Start. Keine öffentliche Freigabe privater Dienste. FRITZ!Box, Starlink und andere geeignete Heimrouter werden berücksichtigt.

## Dokumentation

1. [Gesamtarchitektur und verbindliche Anforderungen](docs/00-plattformarchitektur.md)
2. [Konzept des Paperless-Moduls](docs/01-konzept.md)
3. [Installation (Komponentenübersicht)](docs/02-installation.md)
4. [Scanner](docs/03-scanner.md)
5. [Dokumentenverwaltung](docs/04-dokumentenverwaltung.md)
6. [Backup und Wiederherstellung](docs/05-backup-und-restore.md)
7. [Fernzugriff mit Tailscale](docs/06-fernzugriff.md)

## Vorgehen

Zuerst Hardware, System, Sicherheit, Tailscale, SSO/ZFA und Backup-Grundlage validieren. Erst danach produktive Fachmodule in Betrieb nehmen. Die bisherige Paperless-Planung einschließlich inkrementellem Export, getrennter Konten, Scannerprofilen und Klassifizierung bleibt gültig.

Die modulare Verzeichnisstruktur ist angelegt. Jeder Baustein verfügt über eine eigene README als Installations- und Betriebseinstieg. Der vorhandene Paperless-Entwurf liegt jetzt unter `modules/paperless/`. Keine echte Datenmigration oder Hardwareinstallation durch diese Umstrukturierung.

Konkrete Arbeitspakete ausschließlich als GitHub-Issues. Das Repository bleibt bis zum Abschluss der Datenschutz- und Historienprüfung (Issue #5) privat; keine produktiven Daten, Secrets oder personenbezogenen Konfigurationen in Git.

## Komponenten und Installation

- [Pflichtkern](core/README.md): Host, Netzwerk, Docker, Sicherheit, Tailscale, HTTPS, SSO/ZFA, Monitoring.
- [Fachmodule](modules/README.md): Paperless, Nextcloud, Jellyfin, Portal.
- [Backup und Restore](backup/README.md), [Installationsprofile](profiles/README.md), [Automatisierung](scripts/README.md), [Tests](tests/README.md).
