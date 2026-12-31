# Host- und Containersicherheit

**Status:** Die bestehende Host-, Docker- und Tailscale-Konfiguration sowie frühere gezielte Zugriffstests sind nachstehend dokumentiert. Die tatsächliche vollständige Tailnet-Policy wurde beim letzten lesenden Abgleich nicht unabhängig eingesehen; der Betreiber bestätigte die Fernzugriffstests für V1.1.

Am Referenzgerät sind die IPv4- und IPv6-Eingangsrichtlinien derzeit `ACCEPT`; Docker und Tailscale verwalten eigene Regeln über iptables-nft. Die IPv4-Weiterleitungsrichtlinie ist `DROP`, die IPv6-Weiterleitungsrichtlinie `ACCEPT`; IPv4-Forwarding ist aktiviert und IPv6-Forwarding deaktiviert. Docker- und Tailscale-Ketten sind gemeinsam vorhanden; die `DOCKER-USER`-Ketten enthalten keine zusätzlichen Regeln. Ein loopbackgebundener Testcontainer lieferte lokal eine HTTP-Antwort und war vom lokalen IPv4-Client aus nicht erreichbar. Nach Entfernen des Testcontainers war sein Port geschlossen; SSH war vom lokalen Client erreichbar, der noch nicht eingerichtete HTTPS-Port nicht. Keine Aussage über IPv6-Zugriff, andere LAN-Clients, Tailnet-Clients oder veröffentlichte Containerports ist daraus abzuleiten.

Die zunächst vollständig offene Tailnet-Standardregel wurde durch restriktive Grants ersetzt. Vom registrierten Administrationslaptop wurden SSH und privates HTTPS sowie die Sperre des direkten Paperless-Backend-Ports über IPv4 und IPv6 geprüft. Vom getesteten LAN-Client waren auch die PostgreSQL- und Valkey-Ports nicht erreichbar. Ein Negativtest von einem anderen tatsächlichen Gerät ist nicht nachgewiesen. Der Betreiber bestätigt den eingerichteten zweiten Zugang und die Gerätefreigaben; die vollständige aktuelle Policy wurde beim letzten Abgleich nicht eingesehen. Der Betreiber bestätigte die Fernzugriffstests für V1.1. Die lokalen Host- und Docker-Firewallregeln wurden bei der früheren Prüfung nicht geändert.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Einrichtung

- Bedrohungsmodell: vertrauenswürdige Haushaltsmitglieder; Schutz vor Fehlbedienung, Geräteverlust, kompromittierten Konten oder Clients. Keine zusätzlichen Sicherheitsschichten gegen gegenseitige Angriffe.
- Minimales OS, kontrollierte Sicherheitsupdates, SSH mit Schlüsseln ausschließlich für Administrationsgeräte, einschließlich lokalem Notfallzugang ohne VPN, kein direkter Root-Login; getrennte normale und administrative Rollen.
- Vor Firewall-Änderungen funktionierenden lokalen Notfallzugang sicherstellen. Host- und Docker-Filterung gemeinsam umsetzen, Tailscale-Weiterleitung nur für erforderliche Ziele; konkrete Regeln anhand der realen Schnittstellen/Versionen erstellen und prüfen.
- Keine öffentliche Anwendungsfreigabe, keine UPnP-Portfreigaben, kein Funnel. Private HTTPS-Verbindungen, IPv4/IPv6, restriktive Grants, getrennte Container-Netze/Volumes, minimale Rechte und geschützte Secrets.
- Eigene Kryptografie, privilegierte Container und unnötige Docker-Socket-Mounts vermeiden. Kein zusätzliches VLAN/Firewall-Gerät, IDS, SIEM oder Honeypot als Startvoraussetzung.

## Weitere Prüfungen und Betrieb

Der Betreiber bestätigte die Fernzugriffstests zu Hause und über Mobilfunk für V1.1 (Issue #10). SSH, SMB, Datenbanken, direkten Backendzugriff und Tailscale-Zielrechte bei Änderungen getrennt betrachten; Regeln nach Neustart/Update kontrollieren. Lokale Regeln, Admin-Zugang und sichere Wiederherstellungsverfahren geschützt dokumentieren. Restrisiko: vollständige Host-Kompromittierung kann LAN-Zugriffe ermöglichen.

Konkrete Tests/Regeln: [Issue #1](https://github.com/AxelFinger/paperless-home/issues/1), [Fernzugriff](../../docs/06-fernzugriff.md).
