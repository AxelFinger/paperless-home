# Paperless-ngx

**Status:** Vorhandener Compose-Entwurf, noch nicht auf dem Raspberry Pi getestet.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Voraussetzungen

[Basis](../../core/README.md) und [Backup-Grundlage](../../backup/README.md) vor produktiver Freigabe. Die Compose-Datei ist ein Testentwurf mit Loopback-Port, noch kein abgenommener HTTPS-/Anmeldestack. Sie nutzt weiterhin den bisherigen Standard-Projektnamen `paperless-home`, um unbeabsichtigte neue benannte Volumes durch den Verzeichniswechsel zu vermeiden; bei bestehender Testinstallation tatsächlichen Projektnamen und Volumes prüfen. Lokale .env, Import- und Exportordner liegen im Modulverzeichnis auf der SSD. Docker-Datenwurzel und gegebenenfalls Containerd-Image-Store müssen vorab auf der SSD eingerichtet, verifiziert und gegen Start ohne gültigen Mount geschützt sein. Falls bereits ein alter Testbestand existiert, vorher sichern und Pfade/Volumes kontrolliert migrieren, niemals blind löschen.

## Paperless-Testinstallation

Nach [Host](../../core/host/README.md) und [Docker](../../core/docker/README.md) benötigte Modulwerkzeuge installieren. Nur auf isoliertem Testaufbau mit synthetischen Testdaten; noch keine produktive Freigabe. Vor Ausführung die gemountete SSD anhand ihrer erwarteten UUID prüfen und das Projektverzeichnis für das Betreiberkonto vorbereiten.

```bash
sudo apt install git samba openssl rsync restic
REPOSITORY_URL='<Git-URL des Projekt-Repositories>'
mountpoint -q /srv/home-server || exit 1
cd /srv/home-server
git clone "$REPOSITORY_URL" paperless-home
cd paperless-home/modules/paperless
mkdir -p consume/benutzer-a consume/benutzer-b export
chmod 700 export
umask 077
cp -n .env.example .env
chmod 600 .env
openssl rand -hex 32
openssl rand -hex 32
```

Die beiden zufälligen Werte getrennt in POSTGRES_PASSWORD und PAPERLESS_SECRET_KEY in .env setzen; bei bereits vorhandener .env keine Secrets unbeabsichtigt ersetzen. Außerdem UID/GID des Linux-Kontos (`id -u`, `id -g`) eintragen. Private GitHub-Repositories erfordern eine autorisierte Git-Anmeldung; keine Zugangsdaten ins Repo schreiben. Docker-Befehle mit einem autorisierten Linux-Konto ausführen (Docker-Zugriff entspricht praktisch Root-Zugriff).

```bash
docker compose config --quiet
docker compose pull
docker compose up -d
docker compose ps
docker compose logs -f webserver
docker compose exec webserver createsuperuser
```

Initialen Administrator anlegen. Für den isolierten Test via lokalem SSH-Tunnel zum Loopback-Port auf dem Pi anmelden; keinen LAN-Port veröffentlichen. Danach privaten [HTTPS-Einstieg](../../core/reverse-proxy/README.md) und [Anmeldung](../../core/identity/README.md) prüfen. Konten und Berechtigungen nach [Dokumentenverwaltung](../../docs/04-dokumentenverwaltung.md) konfigurieren, bevor der Scanner freigegeben wird.

Updates nur nach einer erfolgreichen Sicherung: neue Paperless-Version gezielt in .env setzen, Release Notes prüfen, `docker compose pull && docker compose up -d`. PostgreSQL-Hauptversion nicht ohne Datenbankmigration ändern.

Quellen: [Pi Imager](https://www.raspberrypi.com/documentation/computers/imager.html), [Paperless Setup](https://docs.paperless-ngx.com/setup/), [Konfiguration](https://docs.paperless-ngx.com/configuration/). Versionen und Hardware sind im Praxistest zu bestätigen.

## Scanner, Rechte und Dokumente

[Scanner-Installation](../../docs/03-scanner.md) · [Fachkonzept](../../docs/01-konzept.md) · [Dokumentenverwaltung](../../docs/04-dokumentenverwaltung.md). Scanner nur bei Bedarf aktivieren; OCR, zwei private Benutzer, Zuordnung der Tailscale-Identität zum Anwendungskonto und gezielte Freigaben vor Produktivbetrieb testen.

## Backup/Restore und Deinstallation

[Paperless-Sicherung](../../docs/05-backup-und-restore.md) und [Backup-Übersicht](../../backup/README.md). `scripts/backup.sh` und `scripts/restore.sh` sind ausdrücklich nicht freigegebene Prototypen. Stoppen mit `docker compose stop`; beim Entfernen Daten/Volumes behalten, nie pauschal `down -v`. Vor Update und Restore konsistente Sicherung und isolierte Testinstanz.
