# Host- und Containersicherheit

**Status:** Pflichtanforderungen, konkrete Firewall-Regeln und Tests noch offen.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Einrichtung

- Bedrohungsmodell: vertrauenswürdige Haushaltsmitglieder; Schutz vor Fehlbedienung, Geräteverlust, kompromittierten Konten oder Clients. Keine zusätzlichen Sicherheitsschichten gegen gegenseitige Angriffe.
- Minimales OS, kontrollierte Sicherheitsupdates, SSH mit Schlüsseln ausschließlich für Administrationsgeräte, einschließlich lokalem Notfallzugang ohne VPN, kein direkter Root-Login; getrennte normale und administrative Rollen.
- Vor Firewall-Änderungen funktionierenden lokalen Notfallzugang sicherstellen. Host- und Docker-Filterung gemeinsam umsetzen, Tailscale-Weiterleitung nur für erforderliche Ziele; konkrete Regeln anhand der realen Schnittstellen/Versionen erstellen und prüfen.
- Keine öffentliche Anwendungsfreigabe, keine UPnP-Portfreigaben, kein Funnel. Private HTTPS-Verbindungen, IPv4/IPv6, restriktive Grants, getrennte Container-Netze/Volumes, minimale Rechte und geschützte Secrets.
- Eigene Kryptografie, privilegierte Container und unnötige Docker-Socket-Mounts vermeiden. Kein zusätzliches VLAN/Firewall-Gerät, IDS, SIEM oder Honeypot als Startvoraussetzung.

## Abnahme

Erlaubte Zugriffe positiv, unberechtigte Geräte und Ports negativ testen (LAN, Mobilfunk, IPv6). SSH, SMB, Datenbanken, direkter Zugriff am Tailscale-Serve-Einstieg vorbei und Tailscale-Zielrechte separat prüfen; Regeln nach Neustart/Update erneut kontrollieren. Lokale Regeln, Admin-Zugang und sichere Wiederherstellungsverfahren sichern. Restrisiko: vollständige Host-Kompromittierung kann LAN-Zugriffe ermöglichen.

Konkrete Tests/Regeln: [Issue #1](https://github.com/AxelFinger/paperless-home/issues/1), [Fernzugriff](../../docs/06-fernzugriff.md).
