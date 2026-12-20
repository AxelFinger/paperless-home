# Paperless Home

Privates, lokal betriebenes Dokumentenarchiv mit Raspberry Pi 5 (8 GB RAM), Paperless-ngx und Epson WorkForce ES-590W. Zwei persönliche Benutzerkonten, keine Cloud-Dokumentenablage, keine zusätzliche NAS. Verbindlicher verschlüsselter Fernzugriff über Tailscale; lokaler Archivbetrieb bleibt unabhängig davon. Die Installation ist router- und providerunabhängig ausgelegt (z. B. FRITZ!Box, Starlink oder andere Heimrouter).

**Status:** Aufbauphase. Konfiguration und Anleitungen sind ein Startentwurf; der Praxistest auf dem Raspberry Pi steht aus.

## Zielszenario

- Zwei strikt getrennte Konten; gemeinsame Dokumente nur mit gezielter Freigabe.
- Initiale Dokumentenklassifizierung mit einem Pilotkonto und anschließend gemeinsame Überprüfung der Struktur; danach Übernahme des bewährten Ansatzes für das zweite Konto.
- Paperless-Klassifizierung plus lokales regelbasiertes Quality Gate, zunächst ohne externe KI im laufenden Betrieb.
- Tailscale auf demselben Pi: privater Fernzugriff auf Paperless sowie ausgewählte Geräte und Netzlaufwerke für beide Konten, Administration nur für berechtigte Rolle.
- Wöchentliche Datensicherung nur bei Änderungen: inkrementeller Paperless-Export und deduplizierte Sicherungsversionen auf der microSD. Einzeldokument- und Vollrestore für beide Konten.

## Einstieg

1. [Konzept](docs/01-konzept.md)
2. [Installation](docs/02-installation.md)
3. [Scanner](docs/03-scanner.md)
4. [Dokumentenverwaltung](docs/04-dokumentenverwaltung.md)
5. [Backup und Wiederherstellung](docs/05-backup-und-restore.md)
6. [Sicherer Fernzugriff mit Tailscale](docs/06-fernzugriff.md)

Die Docker-Konfiguration liegt im Stammverzeichnis. Zugangsdaten, personenbezogene Dokumente, Datenbanken und Backups gehören nicht in Git.

## Projektorganisation

Nur GitHub-Issues für konkrete Arbeitspakete; keine zusätzlichen Planungsartefakte. Nach einem erfolgreichen Praxistest soll die Anleitung auf einer öffentlichen Projektseite vorgestellt werden.

## Grundlage

- [Paperless-ngx](https://github.com/paperless-ngx/paperless-ngx)
- [Paperless-ngx-Dokumentation](https://docs.paperless-ngx.com/)
- [Raspberry Pi OS](https://www.raspberrypi.com/software/)
