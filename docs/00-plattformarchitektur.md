# Gesamtarchitektur und verbindliche Anforderungen

Stand: 23.12.2026 – Speicherarchitektur nach Hardware-Zwischenabnahme angepasst; vollständige Abnahme ausstehend.

## 1. Ziel und verbindlicher Umfang

Ein privater Heimserver für zwei Personen, zunächst als zuverlässiges Dokumentenarchiv. Raspberry Pi 5 (8 GB), aktiv gekühlt, Raspberry Pi OS (Legacy) Lite 64 Bit (Debian 12 Bookworm, Kernelserie 6.12) auf microSD, USB-SSD (1 TB Ziel) für Docker und sämtliche persistenten Anwendungs-/Arbeitsdaten, kein zweiter Pi und keine NAS als Startvoraussetzung. Bestehende Standardsoftware statt Eigenentwicklung; reproduzierbare Referenzinstallation statt universeller Plattform.

Version 1.0 umfasst ausschließlich Host, Docker Compose, Paperless-ngx (PostgreSQL und Broker), Scanner, Tailscale, Zugriffsschutz, Backup/Restore und notwendige Fehlerüberwachung. Nach Abnahme und Nutzung erst über weitere Fachmodule entscheiden. Keine zusätzlichen Pflichtdienste für hypothetische Anforderungen.

## 2. Aufbau

![Zielarchitektur des Heimservers mit Tailscale, Paperless-ngx, Scanner und Backup](images/architektur-v1.svg)

Logische Zieldarstellung. Tailscale als Hostdienst; Scanner, OCR, Archivierung und Backup funktionieren unabhängig vom VPN. Docker-Daten, Containerd-Speicher soweit verwendet, Datenbank, Archiv, Import und Export liegen auf der per UUID eingehängten SSD (Zielpfad `/srv/home-server`). Docker und SSD-abhängige Dienste dürfen ohne verifiziertes SSD-Mount nicht starten oder auf die Systemkarte ausweichen; SSH und Tailscale bleiben für Administration verfügbar. Normale Webnutzung erfolgt auch zu Hause über Tailscale. Bei VPN-Ausfall ist die normale Weboberfläche gegebenenfalls nicht erreichbar; ein geschützter administrativer Notfallzugang über das LAN (z. B. SSH mit Schlüssel und Tunnel zu lokalem Backend) muss unabhängig davon getestet funktionieren.

## 3. Identität und Berechtigungen

- Zwei getrennte Tailscale-Identitäten und restriktive Grants. MFA am Identitätsanbieter ist für die Administration verbindlich und für das zweite persönliche Konto empfohlen, aber nicht verpflichtend. Benutzer und Geräte benötigen administrative Freigabe. Der Geräte-Schlüsselablauf soll für die drei vorgesehenen Geräte deaktiviert werden; Umsetzung und Gerätefreigabe sind noch nicht nachgewiesen. Das zweite Konto bleibt Member ohne Administrationsrechte. Kein geteiltes Tailscale-Konto.
- Jedes Fachmodul behält eigene Benutzerkonten, Rollen und Objektberechtigungen; zwei normale Paperless-Konten und separate technische Administration. VPN-Zugriff ersetzt keine fachlichen Rechte.
- Ziel: keine weitere interaktive Anmeldung an freigegebenen Anwendungen, soweit sicher mit deren nativen Verfahren möglich. Für Paperless zuerst Tailscale Serve und Remote-User-Authentifizierung prüfen. Der von Serve gesetzte Login-Header muss eindeutig auf das richtige, autorisierte Anwendungskonto abgebildet werden; keine automatischen administrativen Rechte, unbekannte Identitäten nicht freischalten. Nutzergeräte mit benötigter Benutzeridentität nicht als getaggte Maschinen registrieren.
- Backend nur über Loopback bzw. ausschließlich über den vertrauenswürdigen Proxy erreichbar. Keine LAN-/Tailnet-Direktfreigabe eines Backends mit Header-Authentifizierung. Prüfen, dass fremde Header nicht zur Anmeldung führen, fehlende/unerwartete Identität keine Rechte erhält und gesperrte Geräte/Konten keinen Zugriff behalten. API-Authentifizierung nicht vorsorglich auf Header umstellen.
- Separate Benutzerkonten für SMB, native Clients und andere Dienste bleiben, wo technisch nötig. Wenn sichere automatische Anmeldung nicht unterstützt wird, einfache native Anmeldung akzeptieren; keine Passwortspeicher oder eigenen Authentifizierungssysteme entwickeln. Kein Keycloak, Authentik, Authelia oder weiterer IdP als Pflichtkern.
- Browser-Anmeldung, Kontenzuordnung, Logout/Sitzungen, Zugriff nach Gerätewiderruf und Notfallzugang praktisch testen. Die Anmeldung über Tailscale und die Anwendungen sind getrennte Berechtigungsebenen. [Details](../core/identity/README.md).

## 4. Sicherheit und Netzwerk

Vertrauenswürdige Haushaltsmitglieder werden nicht als gegenseitige Angreifer modelliert. Realistische Risiken sind versehentliche Fehlbedienung, kompromittierte Konten/Clients, Geräteverlust, fehlerhafte Konfiguration, unsichere Updates und Ausfall des Pi. Normale Netzwerk- und Anwendungsrechte bleiben wirksam. Kein öffentlich erreichbarer Anwendungsport, Funnel, UPnP-Portfreigaben oder Exit Node. Nur genehmigte Subnetz-Ziele und Ports für beide Benutzer, SSH nur für Administration, SMB-Rechte an jeweiligen Zielsystemen.

Ohne MFA ist die Übernahme des zweiten Kontos bei gestohlenen Zugangsdaten leichter. Ein deaktivierter Geräte-Schlüsselablauf verlängert außerdem die mögliche Nutzbarkeit eines verlorenen oder kompromittierten Geräts, bis es ausdrücklich gesperrt oder entfernt wird. Administrative Freigaben und restriktive Grants begrenzen den Zugang, ersetzen aber weder MFA noch einen rechtzeitigen Geräteentzug.

Host-/Docker-Firewall und Tailscale-Weiterleitung gemeinsam prüfen (IPv4/IPv6, direkte Backend-Zugriffe, Samba-Import nur im benötigten LAN). Minimale Rechte, kontrollierte Updates, Secrets lokal, vertrauenswürdige Images, keine unnötigen privilegierten Container. Keine zusätzliche Firewall-Hardware, VLAN, IDS, SIEM oder Honeypot im Startprofil. Vollständige Host-Kompromittierung bleibt ein Restrisiko. Tailscale ist ein externer Koordinationsdienst, kein Cloud-Dokumentenarchiv. [Fernzugriff](06-fernzugriff.md).

## 5. Paperless

Getrennte private Dokumente, gezielte Freigaben, zwei Scannerprofile, OCR und Suche, Posteingang und Papierkorb (90 Tage). Eigentümerzuordnung deterministisch anhand des Eingangs bzw. authentifizierten Uploads. Zunächst vorhandene Paperless-Workflows und Klassifizierung einsetzen. Eine eigene automatische Qualitätsprüfung erst bei nachgewiesenem Problem und nach ausdrücklicher Entscheidung. Initiale Taxonomie gemeinsam aus einem vielfältigen Pilotbestand eines Kontos; keine Freigabe privater Daten an das andere Konto. [Fachkonzept](01-konzept.md) · [Dokumentenverwaltung](04-dokumentenverwaltung.md).

Die gemeinsame Grundstruktur wird später aus dem ersten realen Dokumentbestand abgeleitet und kann durch private Kategorien der einzelnen Konten ergänzt werden. Native Metadatenregeln und Klassifizierung sollen die Sichtrechte des Dokumenteneigentümers berücksichtigen; manuelle Korrekturen können künftig als Trainingsgrundlage dienen. Eine möglichst automatische Abarbeitung des Posteingangs bleibt Ziel und ist nicht eingerichtet. Keine Übertragung von Dokumenteninhalten an externe KI-Dienste. Bei eigentümerlosen Dokumenten filtert die untersuchte native Zuordnung nicht nach einem Benutzer; diese Grenze und das gemeinsame Trainingsmodell sind in der [Fachdokumentation](04-dokumentenverwaltung.md) beschrieben.

## 6. Backup/Restore

Paperless Document Exporter inkrementell in dauerhaftem Arbeitsordner, Restic verschlüsselt, dedupliziert und versioniert; wöchentlich sowie nach größeren Scan-Sitzungen und vor Updates. Vorhandene Funktionen zur Erkennung unveränderter Stände nutzen und auf tatsächliche Änderungen inklusive Löschungen, Metadaten, Konten und Rechte testen. Keine eigene semantische Erkennungslogik ohne belegten Bedarf.

Separates lokales Backup-Medium (nicht die System-microSD oder produktive SSD), UUID/Mount/Kapazität prüfen. Ein lokal angeschlossenes Medium allein schützt nicht vor Geräteverlust, Brand oder kompromittiertem Host. Unabhängige, räumlich getrennte, verschlüsselte und nicht dauerhaft beschreibbare Kopie (z. B. getrennt aufbewahrtes USB-Medium) vor dauerhafter Nutzung wichtiger Daten organisieren; Medium und Intervalle bei Inbetriebnahme entscheiden. Schlüssel unabhängig sichern. Für den begrenzten Pilot wurden die unabhängige Kopie und der vollständige Host-Neuaufbau vorläufig zurückgestellt; isolierte Restore-Grundtests mit synthetischen Daten wurden durchgeführt. Eine unabhängige Kopie vor Entsorgung wichtiger Originale verifizieren. [Backup-Details](05-backup-und-restore.md).

## 7. Spätere Optionen (nicht beauftragt)

Erst nach erfolgreicher Version 1.0 neu entscheiden:

- Nextcloud (#6): Bedarf an Dateien, Fotos, Kalendern und Kontakten konkretisieren; bestehende Lösungen und Sync prüfen.
- Jellyfin (#9): konkreten Medienbedarf, Direct Play, Speicher und Pi-Leistung prüfen.
- Home-Portal (#8): erst bei mehreren genutzten Diensten, nur einfache berechtigungsabhängige Links zu freigegebenen Diensten; kein eigener PWA-/API-/Status-Stack. Anzeige allein ist kein Zugriffsschutz. Vorhandene Dashboards oder Lesezeichen bevorzugen.
- Keine Installationsprofile, generische Modulsteuerung, gemeinsame Backup-Adapter oder plattformweite Automatisierung ohne Bedarf.

## 8. Umsetzung und Freigabe

1. Issue #1: Hardware/microSD-Boot, SSD-Datenmount, OS, Sicherheit, Docker und Tailscale prüfen.
2. Issues #2/#7: Paperless mit synthetischen Daten und sicherem Anmeldeweg (Serve bevorzugt) einrichten. Kein SSO-Zwang für zukünftige Module.
3. Issue #3: Scannerprofile, OCR, Rechte und Standardklassifizierung testen.
4. Issue #4: Sicherung, Fehlerfälle, Wiederherstellung und unabhängige Kopie; technische Grundabnahme vor echten Daten.
5. Issue #5: Pilotbestand, Alltag beider Konten, VPN und Notfallzugang abnehmen, getestete Referenzanleitung fertigstellen. Repository erst nach Datenschutz- und Historienprüfung öffentlich schalten.

Erste Headless- und Netzwerktests mit Bookworm 6.12.119 sowie SSD-Datenmount und Neustart mit und ohne SSD erfolgreich ([Issue #1](https://github.com/AxelFinger/paperless-home/issues/1)); Docker-Grundtest erfolgreich, Tailscale angemeldet und online. Paperless, PostgreSQL und Broker laufen mit synthetischen Testdokumenten; privates HTTPS und native technische Anmeldung sind geprüft. Die zweite Identität, endgültige Rechte, Backup/Restore und weitere Abnahmen bleiben offen. Details stehen in [Host](../core/host/README.md), [Docker](../core/docker/README.md) und [Paperless](../modules/paperless/README.md). Keine privaten Daten oder Secrets in Git.

## Referenzen

- [Tailscale Serve und Identitätsheader](https://tailscale.com/docs/features/tailscale-serve)
- [Paperless-Konfiguration und Remote User](https://docs.paperless-ngx.com/configuration/)
- [Docker Firewall](https://docs.docker.com/engine/network/packet-filtering-firewalls/)
- [Paperless Administration](https://docs.paperless-ngx.com/administration/)
- [Restic Backup](https://restic.readthedocs.io/en/stable/040_backup.html)
