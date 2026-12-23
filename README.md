# Home Server – private Plattform für selbst gehostete Dienste

Ziel ist ein zuverlässiger, wartbarer Heimserver für zwei Personen. Erste produktive Version: privates Dokumentenarchiv mit Paperless-ngx, Scanner, sicherem Fernzugriff und getesteter Wiederherstellung.

**Status:** Umsetzung begonnen; Bookworm-Headless-Boot und kurze Netzwerktests erfolgreich. Hardware-/Speicherabnahme ausstehend. Die Compose-Datei und Backup-Skripte sind Testentwürfe; keine produktive Freigabe.

## Aktiver Umfang (Version 1.0)

- Raspberry Pi 5 (8 GB), Raspberry Pi OS (Legacy) Lite 64 Bit (Debian 12 Bookworm, Kernelserie 6.12) auf microSD; USB-SSD (1 TB Ziel) für Docker, Anwendungsdaten und Arbeitsverzeichnisse; Docker Compose.
- Paperless-ngx mit zwei getrennten persönlichen Konten und separater Administration, Scanner/OCR und vorhandenen Klassifizierungsfunktionen.
- Tailscale auf demselben Pi, getrennte Identitäten und MFA, private HTTPS-Verbindung per Serve, selektiver Zugriff auf benötigte LAN-Geräte und Laufwerke für beide Benutzer. Keine öffentliche Portfreigabe. FRITZ!Box und Starlink werden konzeptionell berücksichtigt.
- Automatische Anmeldung an Paperless über Tailscale-Identität als zu prüfende Vorzugslösung; Anwendungsrechte bleiben erhalten. Kein eigener Identitätsserver. Bei fehlender Unterstützung native sichere Anmeldung.
- Inkrementeller Paperless-Export, verschlüsselte deduplizierte Restic-Snapshots, separates lokales Sicherungsmedium, getesteter Restore und unabhängige Sicherungskopie. Einfache Überwachung von Fehlern und Kapazität.

## Umsetzung

1. [Host, Netzwerk, Docker, Tailscale](core/README.md) – Issue #1.
2. [Paperless installieren](modules/paperless/README.md) – Issue #2; [Anmeldung](core/identity/README.md) – Issue #7.
3. [Scanner und Klassifizierung](docs/03-scanner.md) – Issue #3; zunächst synthetische Dokumente.
4. [Backup und Restore](docs/05-backup-und-restore.md) – Issue #4; Rechte und Grundrestore vor echten Daten.
5. [Abnahme](tests/README.md) – Issue #5; dokumentierte Pilotnutzung und Veröffentlichung erst nach Datenschutzprüfung.

[Verbindliche Architektur und Abgrenzung](docs/00-plattformarchitektur.md) · [Installationsübersicht](docs/02-installation.md)

## Später – keine Voraussetzungen für Version 1.0

Nextcloud (#6), Jellyfin (#9) und ein einfacher Dienstestart bzw. ein vorhandenes Dashboard (#8). Diese Ideen erst nach fertiger Version 1.0 erneut auf Bedarf prüfen. Keine vorsorgliche Implementierung, keine generische Modulverwaltung.

Das Repository bleibt bis zur erfolgreichen Prüfung der aktuellen Dateien und historischen Git-Referenzen privat (Issue #5). Keine individuellen Daten oder Zugangsdaten in Git. [Projektregeln](AGENTS.md).
