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
| Scanner | Epson WorkForce ES-590W per WLAN |
| Netz | Heimnetz mit beliebigem geeigneten Router (z. B. FRITZ!Box oder Starlink); Pi möglichst per Ethernet, alternativ WLAN |
| Software | Paperless-ngx, PostgreSQL, Redis-kompatibles Valkey, Docker Compose |
| Fernzugriff | Tailscale-Systemdienst auf demselben Pi; privates HTTPS und selektives Subnet Routing |
| Benutzer | Zwei persönliche Konten (benutzer-a und benutzer-b); getrennte Dokumente, Freigaben nur im Ausnahmefall |
| Sicherung | Separates lokales Backup-Medium; inkrementelle Exporte und deduplizierte, versionierte Sicherungen; wöchentlich nur bei Änderungen |

Die aktive Kühlung und das 27-W-Netzteil bilden die Grundlage für den Dauerbetrieb mit USB-SSD für Anwendungsdaten und microSD für das System. Die anfängliche OCR-Konfiguration bleibt bei einem Task-Worker mit zwei Threads; eine Anpassung erfolgt erst anhand von Messwerten im Praxistest. Hardwaregrundlage: [Raspberry Pi 5](https://www.raspberrypi.com/products/raspberry-pi-5/), [27-W-Netzteil](https://www.raspberrypi.com/products/27w-power-supply/).

## Ablauf

Scanner → SMB-Freigabe → Paperless-Import → OCR → Paperless-Klassifizierung → Archiv bzw. Posteingang zur Kontrolle.
Digitale PDFs direkt über die Weboberfläche importieren. Automatisierte E-Mail-Übernahme ist optional und nicht Teil des ersten Aufbaus.

Der Scanner sieht nur den Eingangsordner. Die Datenbank und das Archiv sind keine SMB-Freigaben. Kein Portforwarding ins Internet. Tailscale stellt einen privaten verschlüsselten Fernzugriff auf Paperless und ausgewählte Heimnetzgeräte sowie Laufwerke für beide Benutzer bereit; technische Administration nur für die berechtigte Rolle. Der externe Zugriff hängt vom VPN-Dienst ab, die lokale Dokumentenverarbeitung nicht. Details: [Fernzugriff](06-fernzugriff.md). Ein separates Medium ist das erste lokale Sicherungsziel. Eine unabhängige, räumlich getrennte und verschlüsselte Kopie ist vor dauerhafter Nutzung wichtiger Daten zu organisieren; Medium und Intervalle werden bei Inbetriebnahme festgelegt.

Die anfängliche Taxonomie wird gemeinsam aus umfangreichen Scans eines Pilotkontos entwickelt, geprüft und danach für das zweite Konto nutzbar gemacht. Eine externe KI ist für den laufenden Betrieb nicht erforderlich. Sicherung zusätzlich nach größeren Scan-Sitzungen und vor Updates. Details: [Dokumentenverwaltung](04-dokumentenverwaltung.md), [Backup und Restore](05-backup-und-restore.md).

## Abnahme

- microSD-Boot ohne SSD; Neustart und lokaler Admin-Zugang erfolgreich.
- Zwei Konten funktionieren; gegenseitige private Dokumente sind für normale Benutzer nicht sichtbar.
- Scanprofile weisen Dokumente dem richtigen Benutzer zu.
- Deutsche OCR und Suche funktionieren.
- microSD-Boot mit SSD; SSD-Mount, Docker-Datenpfade und Sperre SSD-abhängiger Dienste bei fehlender/falscher SSD erfolgreich geprüft.
- Inkrementeller Export, Snapshot nur bei relevanten Änderungen, Einzel- und Vollrestore für beide Konten sowie unabhängige Sicherungskopie erfolgreich.
- Posteingang und Standardklassifizierung ermöglichen Prüfung unklarer Zuordnungen; zusätzliche Automatisierung erst bei konkretem Bedarf. Private Daten bleiben getrennt.
- Normaler Webzugriff zu Hause und extern über Tailscale mit bevorzugter automatischer Anmeldung und getrennten Identitäten für beide Konten einschließlich freigegebener Geräte und Laufwerke; unerlaubte Zugriffe blockiert, keine öffentliche Dienstfreigabe.
- Technische Grundabnahme mit synthetischen Testdaten vor Import echter Pilotunterlagen; anschließend Initialisierung und abschließender Alltagstest.
