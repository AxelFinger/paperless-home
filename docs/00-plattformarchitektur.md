# Gesamtarchitektur und verbindliche Anforderungen

V1.0 ist dokumentiert; der Betreiber hat das unabhängige Abschlussreview durchgeführt. Issue #10 dokumentiert die abgeschlossene V1.1-Erweiterung.

## 1. Ziel und verbindlicher Umfang

Ein privater Heimserver für zwei Personen, zunächst als zuverlässiges Dokumentenarchiv. Raspberry Pi 5 (8 GB), aktiv gekühlt, Raspberry Pi OS (Legacy) Lite 64 Bit (Debian 12 Bookworm, Kernelserie 6.12) auf microSD, USB-SSD (1 TB Ziel) für Docker und sämtliche persistenten Anwendungs-/Arbeitsdaten, kein zweiter Pi und keine NAS als Startvoraussetzung. Bestehende Standardsoftware statt Eigenentwicklung; reproduzierbare Referenzinstallation statt universeller Plattform.

Version 1.0 dokumentiert Host, Docker Compose, Paperless-ngx (PostgreSQL und Broker), Scanner, Tailscale, persönliche Netzlaufwerke und Austausch, Zugriffsschutz, lokales Paperless-Backup mit dokumentierter Wiederherstellung sowie notwendige Fehlerüberwachung. V1.1 ergänzte die KI-Weboberfläche und Wachhaltefunktion, V1.2 Nextcloud; Jellyfin ist als weiteres separates Modul eingerichtet.

## 2. Aufbau

![Aktuelle Architektur mit Tailscale, Paperless, lokaler KI, Nextcloud, Jellyfin und Datenträgern](images/architektur-aktuell.svg)

Logische Darstellung des aktuellen Stands; die [historische V1.0-Grafik](images/architektur-v1.svg) bleibt erhalten. Die [Diagrammquelle](images/architektur-aktuell.dot) kann mit Graphviz bearbeitet werden. Tailscale als Hostdienst; Scanner, OCR, Archivierung und Backup funktionieren unabhängig vom VPN. Docker-Daten, Containerd-Speicher soweit verwendet, Datenbank, Archiv, Import und Export liegen auf der per UUID eingehängten SSD (Zielpfad `/srv/home-server`). Docker und SSD-abhängige Dienste dürfen ohne verifiziertes SSD-Mount nicht starten oder auf die Systemkarte ausweichen; SSH und Tailscale bleiben für Administration verfügbar. Normale Webnutzung erfolgt auch zu Hause über Tailscale. Bei VPN-Ausfall ist die normale Weboberfläche gegebenenfalls nicht erreichbar; ein geschützter administrativer Notfallzugang über das LAN (z. B. SSH mit Schlüssel und Tunnel zu lokalem Backend) muss unabhängig davon getestet funktionieren.

## 3. Identität und Berechtigungen

- Zwei getrennte Tailscale-Identitäten und restriktive Grants. Der Betreiber bestätigt den eingerichteten Zugang beider Personen einschließlich Freigaben und ausgewählter Ziele; Policy und Gerätefreigaben wurden beim letzten lesenden Abgleich nicht unabhängig eingesehen. MFA ist für die Administration verbindlich und für das zweite persönliche Konto empfohlen, aber nicht verpflichtend. Benutzer und Geräte benötigen administrative Freigabe. Der Geräte-Schlüsselablauf soll für die drei vorgesehenen Geräte deaktiviert werden; sein tatsächlicher Stand wurde beim Abgleich nicht geprüft. Das zweite Konto bleibt Member ohne Administrationsrechte.
- Jedes Fachmodul behält eigene Benutzerkonten, Rollen und Objektberechtigungen; zwei normale Paperless-Konten und separate technische Administration. VPN-Zugriff ersetzt keine fachlichen Rechte.
- Die native Paperless-Anmeldung nach der Tailscale-Anmeldung ist für V1.0 akzeptiert. Automatisches SSO ist keine Voraussetzung. Die untersuchte Remote-User-Funktion bleibt deaktiviert; keine automatische Anlage unbekannter Konten oder zusätzlichen administrativen Rechte.
- Backend nur über Loopback bzw. ausschließlich über den vertrauenswürdigen Proxy erreichbar. Keine LAN-/Tailnet-Direktfreigabe eines Backends mit Header-Authentifizierung. Prüfen, dass fremde Header nicht zur Anmeldung führen, fehlende/unerwartete Identität keine Rechte erhält und gesperrte Geräte/Konten keinen Zugriff behalten. API-Authentifizierung nicht vorsorglich auf Header umstellen.
- Separate Benutzerkonten für SMB, native Clients und andere Dienste bleiben, wo technisch nötig. Wenn sichere automatische Anmeldung nicht unterstützt wird, einfache native Anmeldung akzeptieren; keine Passwortspeicher oder eigenen Authentifizierungssysteme entwickeln. Kein Keycloak, Authentik, Authelia oder weiterer IdP als Pflichtkern.
- Frühere Anmelde- und Notfallzugangstests sind in [Details](../core/identity/README.md) dokumentiert. Die Fernzugriffstests für V1.1 sind vom Betreiber als positiv bestätigt; Scanner- und Alltagstests erfolgen im laufenden Betrieb. Tailscale und Anwendung bleiben getrennte Berechtigungsebenen.

## 4. Sicherheit und Netzwerk

Vertrauenswürdige Haushaltsmitglieder werden nicht als gegenseitige Angreifer modelliert. Realistische Risiken sind versehentliche Fehlbedienung, kompromittierte Konten/Clients, Geräteverlust, fehlerhafte Konfiguration, unsichere Updates und Ausfall des Pi. Normale Netzwerk- und Anwendungsrechte bleiben wirksam. Kein öffentlich erreichbarer Anwendungsport, Funnel, UPnP-Portfreigaben oder Exit Node. Nur genehmigte Subnetz-Ziele und Ports für beide Benutzer, SSH nur für Administration, SMB-Rechte an jeweiligen Zielsystemen.

Ohne MFA ist die Übernahme des zweiten Kontos bei gestohlenen Zugangsdaten leichter. Ein deaktivierter Geräte-Schlüsselablauf verlängert außerdem die mögliche Nutzbarkeit eines verlorenen oder kompromittierten Geräts, bis es ausdrücklich gesperrt oder entfernt wird. Administrative Freigaben und restriktive Grants begrenzen den Zugang, ersetzen aber weder MFA noch einen rechtzeitigen Geräteentzug.

Host-/Docker-Firewall und Tailscale-Weiterleitung gemeinsam prüfen (IPv4/IPv6, direkte Backend-Zugriffe, Samba-Import nur im benötigten LAN). Minimale Rechte, kontrollierte Updates, Secrets lokal, vertrauenswürdige Images, keine unnötigen privilegierten Container. Keine zusätzliche Firewall-Hardware, VLAN, IDS, SIEM oder Honeypot im Startprofil. Vollständige Host-Kompromittierung bleibt ein Restrisiko. Tailscale ist ein externer Koordinationsdienst, kein Cloud-Dokumentenarchiv. [Fernzugriff](06-fernzugriff.md).

## 5. Paperless

Getrennte private Dokumente, gezielte Freigaben, zwei Scannerprofile, OCR und Suche, Posteingang und Papierkorb (90 Tage). Eigentümerzuordnung deterministisch anhand des Eingangs bzw. authentifizierten Uploads. Zunächst vorhandene Paperless-Workflows und Klassifizierung einsetzen. Eine eigene automatische Qualitätsprüfung erst bei nachgewiesenem Problem und nach ausdrücklicher Entscheidung. Initiale Taxonomie gemeinsam aus einem vielfältigen Pilotbestand eines Kontos; keine Freigabe privater Daten an das andere Konto. [Fachkonzept](01-konzept.md) · [Dokumentenverwaltung](04-dokumentenverwaltung.md).

Die Erstanalyse und eine einmalige Übernahme des damaligen Dokumentbestands sind laut Betreiber erfolgt. Die gemeinsame Grundstruktur kann durch private Kategorien der einzelnen Konten ergänzt werden. Native Metadatenregeln und Klassifizierung sollen die Sichtrechte des Dokumenteneigentümers berücksichtigen; manuelle Korrekturen können künftig als Trainingsgrundlage dienen. Eine möglichst automatische Abarbeitung des Posteingangs bleibt Ziel und ist nicht eingerichtet. Keine Übertragung von Dokumenteninhalten an externe KI-Dienste. Bei eigentümerlosen Dokumenten filtert die untersuchte native Zuordnung nicht nach einem Benutzer; diese Grenze und das gemeinsame Trainingsmodell sind in der [Fachdokumentation](04-dokumentenverwaltung.md) beschrieben.

## 6. Backup/Restore

Paperless Document Exporter inkrementell in dauerhaftem Arbeitsordner, Restic verschlüsselt, dedupliziert und versioniert; wöchentlich sowie nach größeren Scan-Sitzungen und vor Updates. Vorhandene Funktionen zur Erkennung unveränderter Stände nutzen und auf tatsächliche Änderungen inklusive Löschungen, Metadaten, Konten und Rechte testen. Keine eigene semantische Erkennungslogik ohne belegten Bedarf.

Separates lokales Backup-Medium (nicht die System-microSD oder produktive SSD), UUID/Mount/Kapazität prüfen. Das vorhandene verschlüsselte Backup umfasst den Paperless-Export und ausgewählte Host- und Samba-Konfiguration, nicht die allgemeinen Netzlaufwerke, KI-Ergebnisse, Nextcloud-Daten und -Datenbank oder Musik und Jellyfin-Konfiguration. Eine zusätzliche unabhängige Kopie, Sicherung der allgemeinen Netzlaufwerke, ein vollständiger Host-Neuaufbau und ein gesonderter Backup-Nachweis für KI-Ergebnisse sind keine V1.0-Voraussetzungen. Das lokale Medium allein schützt nicht vor gemeinsamem Verlust, Brand oder kompromittiertem Host; die allgemeinen Laufwerke teilen sich sein physisches Ausfallrisiko. Schlüssel unabhängig aufbewahren. Isolierte Restore-Grundtests mit synthetischen Daten sind dokumentiert. [Nachbau](02-installation.md) · [Benutzeranleitung](anleitung-paperless-zugang.md) · [Administration](07-administration.md) · [Backup und Wiederherstellung](05-backup-und-restore.md).

## 7. Nextcloud, Jellyfin und spätere Optionen

Nextcloud wurde nach Version 1.0 eingerichtet:

- [Nextcloud](../modules/nextcloud/README.md) (#12) ist ein eigenständiges
  Modul für Dateien, Kalender, Kontakte und Aufgaben. Die bestehenden
  Samba-Freigaben bleiben maßgeblich; der Zugriff erfolgt privat über Tailscale.
  Parallele Bearbeitung über SMB und Nextcloud wird nicht dienstübergreifend
  synchronisiert oder gesperrt. Die Betreiberbestätigung und der Prüfstand
  stehen in der [Modul-Dokumentation](../modules/nextcloud/README.md).
- [Jellyfin](../modules/jellyfin/README.md) (#9) ist als eigenständiges Modul
  für die gemeinsame Musikbibliothek eingerichtet. Die Pioneer-Wiedergabe über
  kabelgebundenes LAN einschließlich Albumansicht sowie der zweite
  Nextcloud-Musikzugang wurden vom Betreiber bestätigt.

Weiterhin zurückgestellt:

- Home-Portal (#8): erst bei mehreren genutzten Diensten, nur einfache berechtigungsabhängige Links zu freigegebenen Diensten; kein eigener PWA-/API-/Status-Stack. Anzeige allein ist kein Zugriffsschutz. Vorhandene Dashboards oder Lesezeichen bevorzugen.
- Keine Installationsprofile, generische Modulsteuerung, gemeinsame Backup-Adapter oder plattformweite Automatisierung ohne Bedarf.

## 8. Umsetzung und Freigabe

1. Issue #1: Hardware/microSD-Boot, SSD-Datenmount, OS, Sicherheit, Docker und Tailscale prüfen.
2. Issues #2/#7: Paperless mit synthetischen Daten und sicherem Anmeldeweg (Serve bevorzugt) einrichten. Kein SSO-Zwang für zukünftige Module.
3. Issue #3: eingerichtete Scannerprofile und dokumentierte synthetische Tests beschreiben; Scanner- und Alltagstests im Betrieb fortführen.
4. Issue #4: vorhandene lokale Sicherung, dokumentierte Fehlerfälle und Wiederherstellung nachvollziehbar beschreiben.
5. Issue #5: Referenzanleitung dokumentiert; der Betreiber hat das unabhängige Abschlussreview durchgeführt. Das Repository bleibt bis zu einer gesonderten Freigabe privat.
6. Issue #10: KI-Integration und Fernzugriffstests in V1.1 abgeschlossen.

Headless-Boot, SSD-Datenmount und Neustart mit und ohne SSD wurden geprüft. Paperless, Datenbank, Broker und privates HTTPS sind eingerichtet; frühere synthetische Rechte-, Scanner- und Restoretests sind dokumentiert. Das System wird mit realen Dokumenten betrieben. Der zweite persönliche Tailscale-Zugang und die ausgewählten Ziele sind vom Betreiber als eingerichtet bestätigt; ein eigenständiger Policy-Abgleich war bei der Bestandsaufnahme nicht möglich. Details stehen in [Host](../core/host/README.md), [Docker](../core/docker/README.md) und [Paperless](../modules/paperless/README.md).

## Referenzen

- [Tailscale Serve und Identitätsheader](https://tailscale.com/docs/features/tailscale-serve)
- [Paperless-Konfiguration und Remote User](https://docs.paperless-ngx.com/configuration/)
- [Docker Firewall](https://docs.docker.com/engine/network/packet-filtering-firewalls/)
- [Paperless Administration](https://docs.paperless-ngx.com/administration/)
- [Restic Backup](https://restic.readthedocs.io/en/stable/040_backup.html)
