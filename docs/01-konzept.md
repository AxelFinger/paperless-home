# Konzept

## Ziel und Rahmen

Ein privates, papierarmes Büro für zwei Personen. Keine NAS, kein Cloud-Zwang, kein separater Projektmanagementprozess.

| Komponente | Festlegung |
| --- | --- |
| Server | Raspberry Pi 5 mit 4 GB RAM, bisher ungenutzt |
| System | Raspberry Pi OS Lite 64 Bit auf USB-SSD |
| Scanner | Epson WorkForce ES-590W per WLAN |
| Netz | FRITZ!Box; Pi möglichst per Ethernet |
| Software | Paperless-ngx, PostgreSQL, Redis-kompatibles Valkey, Docker Compose |
| Benutzer | Zwei persönliche Konten (benutzer-a und benutzer-b); getrennte Dokumente, Freigaben nur im Ausnahmefall |
| Sicherung | USB-Stick am Pi; versionierte Exporte, Kontrolle und Wiederherstellungstest |

## Ablauf

Scanner → SMB-Freigabe → Paperless-Import → OCR → Zuordnung → Kontrolle → Archiv.
Digitale PDFs direkt über die Weboberfläche importieren. Automatisierte E-Mail-Übernahme ist optional und nicht Teil des ersten Aufbaus.

Der Scanner sieht nur den Eingangsordner. Die Datenbank und das Archiv sind keine SMB-Freigaben. Kein Portforwarding ins Internet. Eine räumlich getrennte Sicherung ist nicht Bestandteil des vereinbarten Aufbaus; ein gemeinsamer Ausfall von Pi und Stick bleibt als Restrisiko bestehen.

## Abnahme

- SSD-Boot ohne microSD; Neustart erfolgreich.
- Zwei Konten funktionieren; gegenseitige private Dokumente sind für normale Benutzer nicht sichtbar.
- Scanprofile weisen Dokumente dem richtigen Benutzer zu.
- Deutsche OCR und Suche funktionieren.
- Export auf USB-Stick und Import auf einer leeren Testinstanz erfolgreich.
- Erst danach produktive Unterlagen importieren.
