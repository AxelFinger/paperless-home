# Gesamtarchitektur und verbindliche Anforderungen

Stand: 21.12.2026 – Zielkonzept, noch nicht implementiert oder auf der Referenzhardware abgenommen.

## 1. Ziel und Leitprinzipien

- Selber hosten statt persönliche Dateien, Kalender und Kontakte bei externen Cloud-Anbietern speichern. Tailscale bleibt zunächst ein externer Koordinationsdienst; dies ist keine vollständige Unabhängigkeit von Drittanbietern.
- Auf einem Raspberry Pi 5 (8 GB RAM) mit USB-SSD (1 TB Ziel), aktiv gekühlt, Raspberry Pi OS Lite 64 Bit. Kein zweiter Pi, keine zusätzliche NAS als Startvoraussetzung. Hardwarewechsel auf arm64 oder x86-64 später ermöglichen.
- Bestehende, etablierte Open-Source-Lösungen und offene Standards bevorzugen. Eigenentwicklung nur für Installation, Integration, notwendige Modulverwaltung, Portal und Tests. Keine eigene Kryptografie, Authentifizierungssoftware oder Medien-/Synchronisierungs-Engine.
- Sicherheit proportional zum privaten Einsatz. Wiederherstellbarkeit, einfache Wartung und reproduzierbare Tests haben Vorrang vor unnötiger Infrastruktur.
- Bestehende Paperless-Anforderungen bleiben erhalten; bei Konflikten mit dem bisherigen Installationsentwurf gilt dieses Zielkonzept.

## 2. Aufbau

```mermaid
flowchart TD
    C[Autorisierte PCs und Smartphones] --> T[Tailscale: privater Fernzugriff]
    L[Lokale Clients] --> P[Privater HTTPS-Einstieg]
    T --> P
    T --> R[Selektives Subnet Routing]
    R --> N[Freigegebene Heimnetzgeräte und Laufwerke]
    P --> I[Zentrale Identität: SSO und ZFA]
    P --> H[Home-Portal]
    P --> D[Paperless]
    P --> F[Nextcloud]
    P --> J[Jellyfin]
    I -. Identität und Rollen .-> H
    I -. unterstützte Integration .-> D
    I -. unterstützte Integration .-> F
    I -. unterstützte Integration .-> J
    D --> B[Versionierte Sicherung]
    F --> B
    J --> B
    I --> B
    H --> B
```

Logische Darstellung, keine bereits implementierte Netzwerktopologie. Tailscale als Hostdienst, selektives Routing unabhängig vom Lebenszyklus der Container. HTTPS und Zugriffsschutz auch bei direktem Modulaufruf. Lokale Nutzung ohne funktionierende externe VPN-Koordination ermöglichen; lokale SSO-Anmeldung und Notfallzugang separat prüfen. Datenbanken, Broker und interne APIs nicht allgemein veröffentlichen.

| Baustein | Status |
| --- | --- |
| Host, Docker, Netzwerk, Sicherheit, Tailscale | Pflichtkern |
| Zentrale Identität, SSO/ZFA | Pflichtkern, Produkt offen |
| Backup/Restore, grundlegendes Monitoring | Pflichtkern |
| Paperless-ngx | Fachmodul, bestehender Entwurf |
| Nextcloud (Dateien, Fotos, Kalender, Kontakte) | Fachmodul, geplant |
| Jellyfin (Film, Serien, Musik) | Fachmodul, geplant |
| Home-Portal | zentraler Einstieg, geplant |

Fachmodule unabhängig installierbar und entfernbar; gemeinsame Kernabhängigkeiten ausdrücklich deklarieren. Für den Referenzhaushalt sind alle Fachmodule vorgesehen. Eine Modulinstallation darf keine Daten oder Konfiguration eines anderen Moduls überschreiben.

## 3. Identität und Anmeldung (verbindlich)

| ID | Anforderung | Priorität |
| --- | --- | --- |
| AUTH-01 | Zentrale Benutzerverwaltung | MUST |
| AUTH-02 | SSO für alle vorgesehenen interaktiven Fachmodule; kein separates Alltagspasswort je Modul | MUST |
| AUTH-03 | ZFA/MFA für zentrale Anmeldung und VPN-Registrierung | MUST |
| AUTH-04 | Offene Standards, insbesondere OIDC | MUST |
| AUTH-05 | Rollenbasierte Berechtigungen, dienstseitige Objekt- und Freigaberechte | MUST |
| AUTH-06 | Getrennte normale Benutzer und technische Administration | MUST |
| AUTH-07 | Zentrale Sperrung, Sitzungs-/Tokenwiderruf soweit unterstützt, verbleibende Sitzungen dokumentieren | MUST |
| AUTH-08 | Lokale Anwendungsidentitäten ohne verpflichtendes Google-/Microsoft-Konto | MUST |
| AUTH-09 | Gesichertes Backup/Restore der Identitätsdaten und Schlüssel | MUST |
| AUTH-10 | Passkeys/FIDO2 einschließlich vorhandener Hardware-Token prüfen | SHOULD |
| AUTH-11 | Gesicherter, getesteter Notfallzugang unabhängig vom SSO-Dienst | MUST |

TOTP nach RFC 6238 über unabhängigen Authenticator (z. B. Aegis auf Android), offline generiert. Kein TOTP-Secret im Portal, keine eigenen Kryptoverfahren. Wiederherstellungscodes getrennt und offline sicher aufbewahren. App-spezifische widerrufbare Zugangsdaten nur für notwendige Clients/Hintergrunddienste (CalDAV, CardDAV, WebDAV etc.) statt gemeinsamer Passwörter; keine Umgehung der interaktiven MFA.

Tailscale-Netzwerkidentitäten und Anwendungsidentitäten unterscheiden; Tailscale nutzt einen unterstützten Identitätsanbieter oder Passkeys. Keine zirkuläre Abhängigkeit bei Registrierung, VPN-Ausfall oder SSO-Restore. Kein blindes Vertrauen in frei gesetzte Proxy-Header; direkter Zugriff darf SSO und Berechtigungen nicht umgehen.

Authelia, Authentik, Keycloak und ggf. schlankere Alternativen vergleichen. Entscheidung erst nach ARM64-/Ressourcen- und Kompatibilitätsprüfung für Paperless, Nextcloud, Jellyfin, Portal, native Apps und lokale Nutzung. SSO ist eine Pflichtanforderung, keine Zusage, dass alle heutigen Clients es bereits unterstützen. Abweichungen vor Produktivfreigabe ausdrücklich entscheiden; keine stillschweigende Ausnahme.

## 4. Sicherheit und Netzwerk

Verbindlich: kein öffentlich erreichbarer Anwendungsport, kein Funnel, keine UPnP-Portfreigaben, IPv4/IPv6 prüfen, privates HTTPS, getrennte Tailscale-Identitäten und restriktive Grants statt Allow-all, SSH nur für Admin-Geräte mit Schlüsseln, keine allgemeinen Freigaben ganzer Subnetze. Beide normalen Benutzer erhalten Zugriff auf jeweils explizit ausgewählte Geräte und Laufwerke. Normale SMB-/Anwendungsrechte bleiben zusätzlich wirksam.

Host-Firewall und Docker-Firewall gemeinsam prüfen (Docker-Portpublikation kann gewöhnliche UFW-Regeln umgehen). Container-Netze, Volumes und Berechtigungen trennen; keine unnötigen privilegierten Container, Docker-Socket-Mounts oder Host-Mounts. Nur vertrauenswürdige Images, kontrollierte Versionsupdates, Ressourcengrenzen nach Messung, minimale Dienste, geschützte Secrets, einfache Überwachung und negative Zugriffstests. Das Portal darf keinen Docker-Socket und keine beliebigen Admin-APIs benötigen.

Start im bestehenden Heimnetz ohne neue Netzwerkhardware. VLAN/externes Firewall-Gerät als optionale spätere Härtung. Kein verpflichtendes IDS, Honeypot oder SIEM. Restrisiko explizit: ein vollständig kompromittierter Pi kann die eigene lokale Firewall ändern und andere erreichbare Heimnetzgeräte angreifen; Tailscale ist keine vollständige LAN-Isolation. Risiken auch durch kompromittierte Clients, Konten, Updates und Fehlkonfiguration berücksichtigen.

## 5. Fachmodule

### Paperless

Bestehende Dokumente [01](01-konzept.md), [03](03-scanner.md), [04](04-dokumentenverwaltung.md) und [05](05-backup-und-restore.md) bleiben fachlich gültig. Strikt getrennte private Dokumente, gezielte Freigaben, Scannerprofile, OCR, Pilotklassifizierung, lokales Quality Gate, keine externe KI im Normalbetrieb, 90-Tage-Papierkorb. SSO-Zuordnung muss Eigentümer und Berechtigungen erhalten.

### Nextcloud

Persönliche und gemeinsame Ordner, Dateien, automatische Fotosicherung, Versionierung, persönliche und gemeinsame Kalender sowie Kontakte. Beispiele für Freigaben: Familie, Urlaub, Geburtstage, gemeinsames Adressbuch. CalDAV/CardDAV/WebDAV und native Apps verwenden; Android DAVx5, iOS-Systemkonten als Kandidaten. Google-/iCloud-Migration mit Datenexport, Testimport und Prüfung der Standardkonten; keine Quelldaten vor verifizierter Sicherung und Synchronisierung löschen. Offline-Nutzung und Re-Sync über Tailscale, beidseitige Änderungen, Freigaben, Konflikte, Löschungen und Geräteverlust testen. Fotos optional mit Nextcloud Photos/Memories; keine parallele Foto-Engine ohne Bedarf.

### Jellyfin

Eigene Medien (Film, Serien, Musik), Benutzerprofile, Wiedergabefortschritt und kompatible Smartphone-/TV-/PC-Clients. Direct Play bevorzugen. Pi 5 ist für aufwendiges Transcoding ungeeignet; hardwarebeschleunigtes Encoding nicht voraussetzen. Tatsächliche Codecs, Clients, Upload/Relay-Durchsatz und Parallelbetrieb mit OCR testen. Medien möglichst nur lesbar einbinden. Kapazität und Sicherungsumfang großer, ggf. wiederbeschaffbarer Mediendateien getrennt entscheiden.

### Home-Portal

Responsive PWA für Android, iOS und Desktop als gemeinsamer Einstieg. Zuerst vorhandene Open-Source-Dashboards bewerten. Installierte Module anhand einer expliziten Modulregistrierung anzeigen; fehlende oder nicht berechtigte Module ausblenden. Links zu Diensten/Apps (soweit Plattform unterstützt), nächste gemeinsame Termine, neue berechtigte Dokumente, System-/Backup-Zustand und Fehler. Keine Kopie von Dokumenten-, Kalender-, Kontakte-, Medien- oder Authenticator-Funktionalität. Keine TOTP-Secrets. Keine Umgehung dienstseitiger Rechte; Statusdaten mit minimalen, möglichst lesenden APIs abrufen. Nutzer- und Admin-Ansicht unterscheiden. Keine Abhängigkeit des Fachbetriebs vom Portal.

## 6. Backup/Restore

Bestehenden inkrementellen Paperless-Export, dauerhaften Arbeitsordner, deduplizierte versionierte Snapshots (Restic bevorzugt), Sicherung bei relevanter Änderung, zusätzlich nach Scan-Sitzungen und vor Updates, Einzel- und Vollrestore beibehalten ([Details](05-backup-und-restore.md)). Die vorhandene nicht bootfähige microSD ist das erste lokale Sicherungsziel; Kapazität vor Erweiterung messen. Sie ist kein vollständiger Schutz vor Brand, Diebstahl oder kompromittiertem Host.

Plattformweit pro Modul Daten, Datenbanken, Konfiguration, Versionsstand, benötigte Secrets und Restore-Reihenfolge definieren. Anwendungskonsistente Sicherung, Verschlüsselung, unabhängige Wiederherstellungsschlüssel, Kapazitäts-/Integritätsprüfung, Fehleralarm sowie isolierte Einzel- und vollständige Wiederherstellung. Ziel zusätzlich eine räumlich getrennte, verschlüsselte und vom Produktivserver nicht dauerhaft beschreibbare Kopie. Medium, Verfahren, RPO/RTO und modulspezifische Intervalle noch festlegen; wöchentliche Sicherung von Paperless nicht ungeprüft auf häufig geänderte Kalender übertragen. Keine Freigabe echter Daten vor erfolgreichem Grundrestore. Datensynchronisierung und Papierkorb ersetzen kein Backup.

## 7. Repository-Struktur

```text
core/       # host, network, docker, security, tailscale, reverse-proxy, identity, monitoring
modules/    # paperless, nextcloud, jellyfin, portal
backup/     # gemeinsame Sicherungslogik, modulbezogene Adapter
tests/      # integration, security, restore
docs/       # Konzepte, Installation, Betrieb
scripts/    # plattformweite Automatisierung
profiles/   # Installationsprofile
```

Die Verzeichnisstruktur ist angelegt; jede Komponente hat eine README. Paperless-Compose-Datei, .env.example und Backup-Prototypen liegen unter modules/paperless/; der bisherige Standardprojektname bleibt explizit erhalten. Alle übrigen Komponenten sind Installationsentwürfe bzw. offene Produktentscheidungen, keine lauffähigen Stacks. Bei bestehenden lokalen Testdaten Pfade, Compose-Projektname, Volumes, Rechte und Rückbau vor Migration prüfen. Modulverträge: Abhängigkeiten, Konfiguration, Zugang, Ressourcen, install/update/remove, persistente Daten, Backup/Restore, Status und Abnahmetests. Datenlöschung nur ausdrücklich, nicht bei normaler Deinstallation.

## 8. Umsetzung und Freigabe

1. Hardware/OS, Host-Härtung, Docker und Tailscale.
2. SSO/ZFA auswählen, integrieren und abnehmen, einschließlich lokaler Nutzung und Notfallzugang.
3. Backup-Grundlage und Wiederherstellungsprobe (einschließlich Identitätsdienst).
4. Paperless mit Scanner, Rechte- und Backup-Grundabnahme, erst dann reale Pilotunterlagen.
5. Nextcloud und gemeinsame Kalender/Kontakte, Migration nach Tests.
6. Jellyfin und Ressourcen-/Parallelbetrieb.
7. Portal und einfache Statusüberwachung.
8. Gesamtwiederherstellung auf leerer Testinstallation, Sicherheits-/Negativtests, Datenschutzprüfung vor Veröffentlichung.

Alle Implementierungen sind noch zu testen. Keine Produktivfreigabe allein aufgrund dieses Konzepts. Keine privaten Daten, Netzdetails, Secrets oder personenbezogenen Screenshots in Git.

## Referenzen

- [Tailscale Grants](https://tailscale.com/docs/features/access-control/grants/grants-explained)
- [Tailscale Identitätsanbieter und MFA](https://tailscale.com/docs/integrations/identity)
- [Docker Firewall](https://docs.docker.com/engine/network/packet-filtering-firewalls/)
- [RFC 6238 TOTP](https://www.rfc-editor.org/rfc/rfc6238)
- [Nextcloud Android](https://docs.nextcloud.com/server/stable/user_manual/en/groupware/sync_android.html), [iOS](https://docs.nextcloud.com/server/stable/user_manual/en/groupware/sync_ios.html)
- [Jellyfin Hardwarebeschleunigung](https://jellyfin.org/docs/general/post-install/transcoding/hardware-acceleration/)
