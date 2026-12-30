# Home Server – private Plattform für selbst gehostete Dienste

Ziel ist ein zuverlässiger, wartbarer Heimserver für zwei Personen. Erste produktive Version: privates Dokumentenarchiv mit Paperless-ngx, Scanner, sicherem Fernzugriff und getesteter Wiederherstellung.

**Status:** Die Referenzinstallation ist eingerichtet und wird genutzt. Host, Speicher, Paperless, Scanner, Netzlaufwerke und lokales Backup wurden in Teilen praktisch geprüft; die Dokumentations- und unabhängige Abschlussprüfung für V1.0 stehen noch aus. Details und Nachweisart stehen in der [Architektur](docs/00-plattformarchitektur.md).

## Aktiver Umfang (Version 1.0)

- Raspberry Pi 5 (8 GB), Raspberry Pi OS (Legacy) Lite 64 Bit (Debian 12 Bookworm, Kernelserie 6.12) auf microSD; USB-SSD (1 TB Ziel) für Docker, Anwendungsdaten und Arbeitsverzeichnisse; Docker Compose.
- Paperless-ngx mit zwei getrennten persönlichen Konten und separater Administration, Scanner/OCR und vorhandenen Klassifizierungsfunktionen.
- Tailscale auf demselben Pi mit getrennten Identitäten und privatem HTTPS per Serve. Der Betreiber bestätigt den eingerichteten Zugang beider Benutzer zu den jeweils ausgewählten Zielen; die konkrete Policy wurde beim letzten Dokumentationsabgleich nicht unabhängig eingesehen. Keine öffentliche Portfreigabe.
- Native Paperless-Anmeldung nach Tailscale; ein automatisches SSO ist für V1.0 nicht erforderlich. Separate Anwendungsrechte bleiben erhalten.
- Inkrementeller Paperless-Export, verschlüsselte deduplizierte Restic-Snapshots auf einem separaten lokalen Medium, dokumentierte synthetische Restore-Grundtests und lokale Überwachung. Allgemeine Netzlaufwerke und KI-Ergebnisse sind nicht Bestandteil dieses Backups; eine unabhängige Kopie ist nicht eingerichtet und keine V1.0-Voraussetzung.

## Umsetzung

1. [Host, Netzwerk, Docker, Tailscale](core/README.md) – Issue #1.
2. [Paperless installieren](modules/paperless/README.md) – Issue #2; [Anmeldung](core/identity/README.md) – Issue #7.
3. [Scanner und Klassifizierung](docs/03-scanner.md) – Issue #3; Scanner- und Alltagstests laufen im Betrieb.
4. [Backup und Restore](docs/05-backup-und-restore.md) – Issue #4; Rechte und Grundrestore vor echten Daten.
5. [Abnahme](tests/README.md) – Issue #5; Veröffentlichung erst nach Datenschutz- und Referenzprüfung.

[Verbindliche Architektur und Abgrenzung](docs/00-plattformarchitektur.md) · [Installationsübersicht](docs/02-installation.md)

## Später – keine Voraussetzungen für Version 1.0

Der vorhandene [KI-Pilot](modules/paperless-ki/README.md) wird für Folgeanalyse, Import und Wachhalten des Modellrechners in V1.1 fertiggestellt; auch Fernzugriffstests zu Hause und über Mobilfunk gehören zu [Issue #10](https://github.com/AxelFinger/paperless-home/issues/10). Scanner- und Alltagstests erfolgen im laufenden Betrieb. Eine unabhängige Sicherungskopie, die Sicherung allgemeiner Netzlaufwerke, ein vollständiger Host-Neuaufbau und ein gesonderter Backup-Nachweis für KI-Ergebnisse sind keine V1.0-Voraussetzungen; ihr Fehlen bleibt transparent.

Nextcloud (#6), Jellyfin (#9) und ein einfacher Dienstestart bzw. ein vorhandenes Dashboard (#8) bleiben zurückgestellt. Keine vorsorgliche Implementierung oder generische Modulverwaltung.

Das Repository bleibt bis zur erfolgreichen Prüfung der aktuellen Dateien und historischen Git-Referenzen privat (Issue #5). Keine individuellen Daten oder Zugangsdaten in Git. [Projektregeln](AGENTS.md).
