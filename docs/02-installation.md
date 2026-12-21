# Installation

> **Status:** Bisheriger Paperless-Installationsentwurf, nicht produktiv freigegeben. Vor produktivem Start Pflichtkern, HTTPS, SSO/ZFA und Backup nach der [Gesamtarchitektur](00-plattformarchitektur.md) umsetzen und testen. Die folgenden HTTP-/Compose-Schritte sind ausschließlich ein isolierter Testaufbau mit synthetischen Daten.

## Raspberry Pi

Zielhardware: Raspberry Pi 5 mit 8 GB RAM, 27-W-USB-C-Netzteil, aktiv gekühltem Gehäuse und externer USB-SSD (1 TB). Den Kühlkörper und Lüfter nach Anleitung des Gehäuses montieren. Die microSD-Karte dient anschließend ausschließlich der Datensicherung; kein Betriebssystem auf der microSD.

1. Raspberry Pi Imager auf Windows starten, Raspberry Pi 5 und Raspberry Pi OS Lite (64 Bit) auswählen.
2. USB-SSD als Ziel wählen (Achtung: Ziel wird gelöscht). Hostname `paperless`, persönliches Linux-Konto, SSH mit Schlüssel und Zeitzone konfigurieren.
3. SSD an einen blauen USB-3-Port anschließen, microSD entfernen und booten. Bei Bedarf den USB-Boot im EEPROM über Raspberry Pi Imager vorbereiten. Das 27-W-Netzteil (5 V / 5 A) verwenden und die Backup-microSD erst nach dem erfolgreichen SSD-Boot einsetzen.
4. Über SSH anmelden; mit `findmnt /` und `lsblk -o NAME,SIZE,MODEL,TRAN,MOUNTPOINTS` kontrollieren, dass die SSD verwendet wird. Mit `free -h` den Arbeitsspeicher (8-GB-Modell) und mit `vcgencmd get_throttled` mögliche Stromversorgungs- oder Temperaturwarnungen prüfen.
5. Den Pi und Scanner mit demselben lokalen Netz verbinden. Die Anleitung gilt gleichermaßen für FRITZ!Box, Starlink und andere Heimrouter. Ethernet bevorzugen; bei Starlink hängt die Verfügbarkeit eines Ethernet-Anschlusses von der Routergeneration ab. Falls möglich, im Router eine DHCP-Reservierung für den Pi einrichten (bei einer FRITZ!Box beispielsweise in den Eigenschaften des Netzwerkgeräts unter Heimnetz → Netzwerk). Unterstützt der Router diese nicht, zunächst die lokale IPv4-Adresse, Subnetzmaske, den DHCP-Bereich und das Gateway ermitteln; erst dann eine konfliktfreie statische Adresse außerhalb des DHCP-Pools konfigurieren, sofern das Netz dies ermöglicht. Keine pauschale IP-Adresse vorgeben. Die Adresse muss nach einem Neustart stabil sein, da sie in der Compose-Konfiguration verwendet wird. Siehe [FRITZ!Box: feste DHCP-Zuweisung am Beispiel der 7590](https://fritz.com/apps/knowledge-base/FRITZ-Box-7590/201_netzwerkgerat-immer-die-gleiche-ip-adresse-von-fritz-box-zuweisen-lassen) und [Starlink-Router / Ethernet](https://starlink.com/support/article/0b372c01-c692-8920-8396-ffb7f429aab1).

## Fernzugriff

Tailscale verbindlich direkt auf Raspberry Pi OS installieren, nicht im Docker-Stack. Der Installationsweg ist für alle geeigneten Heimrouter gleich; weder ein Router-VPN noch eine eingehende Portweiterleitung muss eingerichtet werden. Nach der lokalen Netzwerkkonfiguration die getrennten VPN-Identitäten, rollenbasierten Zugriffsregeln und ausgewählten Subnetzrouten einrichten. Paperless erst nach lokaler Installation und Prüfung über privates HTTPS bereitstellen. Details und Abnahme: [Fernzugriff mit Tailscale](06-fernzugriff.md).

## Backup-microSD

Nach erfolgreichem SSD-Boot die microSD als nicht bootfähigen Datenträger vorbereiten, USB-SSD in der Bootreihenfolge bevorzugen und bei erneutem Start den SSD-Boot bestätigen. Die Karte wird über UUID als Backup-Ziel eingehängt; Details und noch ausstehende Implementierung siehe [Backup und Restore](05-backup-und-restore.md).

## Docker und Repository

System aktualisieren: `sudo apt update && sudo apt full-upgrade`. Docker Engine und Compose-Plugin gemäß [offizieller Debian-Anleitung](https://docs.docker.com/engine/install/debian/) installieren, passend zur Debian-Basis und arm64. Git, Samba, OpenSSL und rsync installieren:

```bash
sudo apt install git samba openssl rsync
REPOSITORY_URL='<Git-URL des Projekt-Repositories>'
git clone "$REPOSITORY_URL" paperless-home
cd paperless-home
mkdir -p consume/benutzer-a consume/benutzer-b export
chmod 700 export
umask 077
cp -n .env.example .env
openssl rand -hex 32
openssl rand -hex 32
```

Die beiden zufälligen Werte getrennt in POSTGRES_PASSWORD und PAPERLESS_SECRET_KEY in .env setzen. Außerdem die stabile lokale IPv4-Adresse des Pi und UID/GID des Linux-Kontos (`id -u`, `id -g`) eintragen. Private GitHub-Repositories erfordern eine autorisierte Git-Anmeldung; keine Zugangsdaten ins Repo schreiben. Docker-Befehle mit einem autorisierten Linux-Konto ausführen (Docker-Zugriff entspricht praktisch Root-Zugriff).

```bash
docker compose config --quiet
docker compose pull
docker compose up -d
docker compose ps
docker compose logs -f webserver
docker compose exec webserver createsuperuser
```

Initialen Administrator anlegen, danach im Browser `http://<Pi-IP>:8000` öffnen. Konten und Berechtigungen nach [Dokumentenverwaltung](04-dokumentenverwaltung.md) konfigurieren, bevor der Scanner freigegeben wird.

Updates nur nach einer erfolgreichen Sicherung: neue Paperless-Version gezielt in .env setzen, Release Notes prüfen, `docker compose pull && docker compose up -d`. PostgreSQL-Hauptversion nicht ohne Datenbankmigration ändern.

Quellen: [Pi Imager](https://www.raspberrypi.com/documentation/computers/imager.html), [Paperless Setup](https://docs.paperless-ngx.com/setup/), [Konfiguration](https://docs.paperless-ngx.com/configuration/). Versionen und Hardware sind im Praxistest zu bestätigen.
