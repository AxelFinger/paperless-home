# Docker Engine und Compose

**Status:** Installationsentwurf; ARM64-Praxistest offen.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Installation

1. [Host](../host/README.md) und [Sicherheit](../security/README.md) vorbereiten.
2. Docker Engine und Compose-Plugin passend zur Debian-Basis und arm64 nach der [offiziellen Debian-Anleitung](https://docs.docker.com/engine/install/debian/) installieren. Docker-Zugriff entspricht praktisch Root-Zugriff; nur Administratoren berechtigen.
3. Git und OpenSSL für Installation und lokale Secrets bereitstellen: `sudo apt install git openssl`.
4. `docker version` und `docker compose version` prüfen; Testcontainer ohne veröffentlichte Ports einsetzen und entfernen.
5. Pro Fachmodul aus dessen Verzeichnis arbeiten. Eigene Compose-Projektnamen, Netze, Volumes und lokale .env-Dateien. Keine gemeinsame pauschale Netzwerkfreigabe.

## Betrieb und Prüfung

Vor Updates Backup, Release Notes und Versionen prüfen. Keine unkontrollierten Hauptversionswechsel. Docker-Portpublikation zusammen mit Host-/Tailscale-Firewall testen; [Docker Firewall](https://docs.docker.com/engine/network/packet-filtering-firewalls/). Keine ungewollt veröffentlichten Ports oder privilegierten Container. Konfiguration, Images/Versionen und persistente Daten je Modul sichern; nicht Container-Laufzeitdaten als Backup betrachten.
