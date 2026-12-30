# Konzept

> **Einordnung:** Dieses Dokument beschreibt das Paperless-Fachmodul. Das übergeordnete Zielkonzept und die verbindlichen Anmelde- und Sicherheitsanforderungen stehen in der [Gesamtarchitektur](00-plattformarchitektur.md).

## Ziel und Rahmen

Ein privates, papierarmes Büro für zwei Personen. Keine NAS, keine Cloud-Dokumentenablage, kein separater Projektmanagementprozess. Tailscale ist verbindlich und dient auch zu Hause als normaler Webzugang; Scanner, OCR und Sicherung bleiben unabhängig davon. Lokaler administrativer Notfallzugang ohne VPN.

| Komponente | Festlegung |
| --- | --- |
| Server | Raspberry Pi 5, 8 GB RAM, BCM2712 (vier CPU-Kerne, 2,4 GHz) |
| Stromversorgung | Raspberry Pi USB-C-Netzteil, 27 W (5 V / 5 A) |
| Gehäuse / Kühlung | Gehäuse mit Lüfter und Kühlkörper |
| microSD | Starter-Kit, 128 GB laut Produktbeschreibung (Lieferumfang prüfen); Systemdatenträger |
| Anwendungs- und Archivspeicher | Externe USB-SSD, 1 TB (Zielkonfiguration); Docker, Datenbank, Import, Archiv und Export |
| System | Raspberry Pi OS (Legacy) Lite 64 Bit (Debian 12 Bookworm, Kernelserie 6.12) auf microSD |
| Scanner | Epson WorkForce ES-590W (J382B) |
| Netz | Heimnetz mit beliebigem geeigneten Router (z. B. FRITZ!Box oder Starlink); Pi möglichst per Ethernet, alternativ WLAN |
| Software | Paperless-ngx, PostgreSQL, Redis-kompatibles Valkey, Docker Compose |
| Fernzugriff | Tailscale-Systemdienst auf demselben Pi; privates HTTPS und selektiv freigegebene Ziele |
| Benutzer | Zwei persönliche Konten (benutzer-a und benutzer-b); getrennte Dokumente, Freigaben nur im Ausnahmefall |
| Sicherung | Separates lokales Backup-Medium; inkrementelle Exporte und deduplizierte, versionierte Sicherungen; wöchentlich |

Die aktive Kühlung und das 27-W-Netzteil bilden die Grundlage für den Dauerbetrieb mit USB-SSD für Anwendungsdaten und microSD für das System. Die anfängliche OCR-Konfiguration bleibt bei einem Task-Worker mit zwei Threads; eine Anpassung erfolgt erst anhand von Messwerten im Praxistest. Hardwaregrundlage: [Raspberry Pi 5](https://www.raspberrypi.com/products/raspberry-pi-5/), [27-W-Netzteil](https://www.raspberrypi.com/products/27w-power-supply/).

## Ablauf

Scanner → SMB-Freigabe → Paperless-Import → OCR → Paperless-Klassifizierung → Archiv bzw. Posteingang zur Kontrolle.
Digitale PDFs direkt über die Weboberfläche importieren. Automatisierte E-Mail-Übernahme ist optional und nicht Teil des ersten Aufbaus.

Der Scanner sieht nur den Eingangsordner. Die Datenbank und das Archiv sind keine SMB-Freigaben. Kein Portforwarding ins Internet. Der Betreiber bestätigt den eingerichteten Tailscale-Zugriff beider Personen auf die jeweils ausgewählten Ziele; Fernzugriffstests gehören zu V1.1. Die lokale Dokumentenverarbeitung ist vom VPN unabhängig. Details: [Fernzugriff](06-fernzugriff.md). Das separate lokale Medium sichert Paperless und ausgewählte Konfiguration. Eine unabhängige Kopie und die Sicherung der allgemeinen Netzlaufwerke sind nicht eingerichtet und keine V1.0-Voraussetzung; das gemeinsame Verlustrisiko bleibt bestehen.

Die anfängliche Taxonomie wird gemeinsam aus umfangreichen Scans eines Pilotkontos entwickelt, geprüft und danach für das zweite Konto nutzbar gemacht. Eine externe KI ist für den laufenden Betrieb nicht erforderlich. Sicherung zusätzlich nach größeren Scan-Sitzungen und vor Updates. Details: [Dokumentenverwaltung](04-dokumentenverwaltung.md), [Backup und Restore](05-backup-und-restore.md).

## Dokumentierter Stand und weitere Prüfung

- microSD-Boot ohne SSD; Neustart und lokaler Admin-Zugang erfolgreich.
- Zwei Konten funktionieren; gegenseitige private Dokumente sind für normale Benutzer nicht sichtbar.
- Scanprofile weisen Dokumente dem richtigen Benutzer zu.
- Deutsche OCR und Suche funktionieren.
- microSD-Boot mit SSD; SSD-Mount, Docker-Datenpfade und Sperre SSD-abhängiger Dienste bei fehlender/falscher SSD erfolgreich geprüft.
- Inkrementeller Export und verschlüsseltes lokales Backup sind eingerichtet; Einzel- und isolierter Vollrestore wurden mit synthetischen Daten geprüft. Restic 0.14 kann auch bei unverändertem Bestand einen zusätzlichen deduplizierten Snapshot erzeugen. Eine unabhängige Kopie ist keine V1.0-Voraussetzung.
- Posteingang und Standardklassifizierung ermöglichen Prüfung unklarer Zuordnungen; zusätzliche Automatisierung erst bei konkretem Bedarf. Private Daten bleiben getrennt.
- Die native Paperless-Anmeldung nach Tailscale ist akzeptiert; Zugriff des zweiten Kontos und ausgewählte Ziele sind vom Betreiber als eingerichtet bestätigt. Weitere Tests zu Hause und über Mobilfunk gehören zu V1.1.
- Technische Grundtests mit synthetischen Daten sind dokumentiert; Scanner- und Alltagstests erfolgen im laufenden Betrieb. Der vorhandene KI-Pilot wird in V1.1 fertiggestellt.
