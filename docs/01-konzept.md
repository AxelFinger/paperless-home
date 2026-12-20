# Konzept

## Ziel und Rahmen

Ein privates, papierarmes Büro für zwei Personen. Keine NAS, kein Cloud-Zwang, kein separater Projektmanagementprozess.

| Komponente | Festlegung |
| --- | --- |
| Server | Raspberry Pi 5, 8 GB RAM, BCM2712 (vier CPU-Kerne, 2,4 GHz) |
| Stromversorgung | Raspberry Pi USB-C-Netzteil, 27 W (5 V / 5 A) |
| Gehäuse / Kühlung | Gehäuse mit Lüfter und Kühlkörper |
| microSD | Starter-Kit, 128 GB laut Produktbeschreibung (Lieferumfang prüfen); nur Reserve / Diagnose |
| System- und Archivspeicher | Externe USB-SSD, 1 TB (Zielkonfiguration) |
| System | Raspberry Pi OS Lite 64 Bit auf USB-SSD |
| Scanner | Epson WorkForce ES-590W per WLAN |
| Netz | Heimnetz (z. B. Starlink-Router); Pi möglichst per Ethernet, alternativ WLAN |
| Software | Paperless-ngx, PostgreSQL, Redis-kompatibles Valkey, Docker Compose |
| Benutzer | Zwei persönliche Konten (benutzer-a und benutzer-b); getrennte Dokumente, Freigaben nur im Ausnahmefall |
| Sicherung | USB-Stick am Pi; versionierte Exporte, Kontrolle und Wiederherstellungstest |

Die aktive Kühlung und das 27-W-Netzteil bilden die Grundlage für den Dauerbetrieb mit USB-SSD und Backup-Stick. Die anfängliche OCR-Konfiguration bleibt bei einem Task-Worker mit zwei Threads; eine Anpassung erfolgt erst anhand von Messwerten im Praxistest. Hardwaregrundlage: [Raspberry Pi 5](https://www.raspberrypi.com/products/raspberry-pi-5/), [27-W-Netzteil](https://www.raspberrypi.com/products/27w-power-supply/).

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
