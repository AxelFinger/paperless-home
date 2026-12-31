# Nachbau der Referenzinstallation

Diese Anleitung führt von einem frischen Raspberry Pi zu Paperless, Scannerimport, Netzlaufwerken und lokalem Backup. Ergänzend verweisen die Modul-Anleitungen auf die eingerichtete KI, Nextcloud und Jellyfin. **Ein vollständiger Neuaufbau nach dieser Anleitung wurde noch nicht praktisch durchgeführt.** Einzelne Einrichtungsschritte, synthetische Scanner- und Rechteprüfungen sowie ein isolierter Paperless-Restore sind für das Referenzsystem dokumentiert; der Betreiber bestätigte die Fernzugriffstests. Den jeweiligen Prüfstand beschreiben die Modul-READMEs.

## 1. Voraussetzungen und Platzhalter

| Benötigt | Referenz und Zweck |
| --- | --- |
| Rechner | Raspberry Pi 5 mit 8 GB RAM, aktivem Kühler und geeignetem 27-W-Netzteil |
| System | microSD mit Raspberry Pi OS (Legacy) Lite, 64 Bit, Debian 12 Bookworm; Referenzkernel 6.12.119 |
| Daten | USB-SSD, ungefähr 1 TB, für Docker, Containerd und Paperless |
| Backup und Dateien | Zusätzliches USB-Laufwerk, ungefähr 1 TB, mit vier ext4-Partitionen für Backup, persönliches Laufwerk A, persönliches Laufwerk B und Austausch |
| Netzwerk | Funktionsfähiges lokales Netz und Internetzugang; Ethernet für den Pi empfohlen |
| Bedienung | Administrationsrechner mit SSH-Client; zwei persönliche Tailscale- und Paperless-Konten sowie separates technisches Administrationskonto |
| Scanner | Netzwerkfähiger Scanner mit Scan-to-SMB. Das vom Betreiber anhand des Typenschilds bestätigte Referenzmodell ist Epson WorkForce ES-590W; bei der letzten Bestandsaufnahme antwortete dessen Weboberfläche nicht. |

Andere Pi-Modelle, Datenträgergrößen, OS-Versionen, Router und Scanner sind Varianten und für diesen Nachbau nicht vollständig getestet. Die konkreten Versionen und Ergebnisse stehen in [Host](../core/host/README.md), [Docker](../core/docker/README.md) und [Paperless](../modules/paperless/README.md).

In Befehlen und Konfigurationsdateien stehen Großbuchstaben in spitzen Klammern für **eigene lokal zu ermittelnde Werte**. Ersetze den gesamten Platzhalter einschließlich Klammern; Befehle mit Platzhaltern nicht unverändert ausführen. `benutzer-a` und `benutzer-b` sind neutrale Beispiele. Wähle eigene Kontonamen und Passwörter; keine produktiven Adressen, UUIDs oder Zugangsdaten ins Repository schreiben. `127.0.0.1` bezeichnet immer nur das jeweils lokale Gerät und ist kein Beispiel für eine private Netzwerkadresse.

Für die nachfolgenden Befehle wird auf dem Pi eine **eigene geprüfte Projektkopie** vorausgesetzt. Auf einem neuen System beispielsweise `git` installieren und das Repository über dessen tatsächliche Adresse klonen; die Adresse lokal einsetzen:

```sh
sudo apt update
sudo apt install -y git openssl acl parted e2fsprogs
git clone <REPOSITORY-URL> "$HOME/paperless-home"
cd "$HOME/paperless-home"
```

Alle `sudo`-Befehle richten sich an ein ausdrücklich für die lokale Administration freigeschaltetes Konto. Ein öffentlicher Root-Login ist nicht erforderlich.

## 2. Systemkarte und erster SSH-Zugang

**Ziel:** headless starten und einen funktionierenden lokalen Notfallzugang haben, bevor Netzwerk und Speicher verändert werden.

1. Mit Raspberry Pi Imager das oben genannte Lite-System auf die **System-microSD** schreiben. Das gewählte Ziel wird dabei gelöscht. Im Imager ein eigenes Administrationskonto, Zeitzone, SSH und bei Bedarf WLAN konfigurieren. Den Gerätenamen und die Zugangsdaten nur lokal notieren.
2. Pi per Ethernet anschließen und booten. Die lokale Adresse am eigenen Router oder mit dessen Geräteübersicht ermitteln. Vom Administrationsrechner anmelden und den eigenen Wert einsetzen:

   ```sh
   ssh <ADMIN-BENUTZER>@<LOKALE-SERVER-ADRESSE>
   ```

3. Einen eigenen SSH-Schlüssel hinterlegen und **in einer zweiten Sitzung** prüfen. Erst danach gegebenenfalls Passwortanmeldung einschränken. Die laufende Sitzung bis zum Erfolg offen lassen. SSH bleibt auch ohne Tailscale der administrative Notfallzugang.
4. Auf dem Pi prüfen:

   ```sh
   findmnt -M / -o SOURCE,FSTYPE,TARGET
   free -h
   systemctl is-active ssh
   ip -brief address
   ```

**Erfolg:** Root-Dateisystem liegt auf der microSD, SSH ist aktiv und die zweite Schlüsselsitzung funktioniert. Bei fehlender Verbindung Stromversorgung, Router-Geräteliste und Imager-Einstellungen kontrollieren; nicht zuerst den einzigen SSH-Zugang umkonfigurieren. Das Referenzgerät verwendet DHCP. Wenn keine Reservierung möglich und der DHCP-Bereich nicht zuverlässig bekannt ist, DHCP beibehalten; eine statische Adresse nicht allein aufgrund eines Pingtests wählen. Vorgehen bei Änderungen: [Netzwerk](../core/network/README.md).

## 3. Daten-SSD und zusätzliches Laufwerk vorbereiten

**Ziel:** Systemkarte, Daten-SSD und Backup-/Dateilaufwerk eindeutig unterscheiden. Die folgenden Partitionierungsschritte sind nur für **neue oder ausdrücklich zur vollständigen Löschung freigegebene** Datenträger gedacht. Vor jedem destruktiven Befehl Modell, Kapazität, Gerätekennung und Mountstatus erneut abgleichen; wechselnde Namen wie `/dev/sda` allein reichen nicht. Bei Zweifeln abbrechen. Auf einer vorhandenen Installation nichts formatieren.

```sh
findmnt -M / -o SOURCE,FSTYPE,TARGET
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,FSTYPE,UUID,MOUNTPOINTS
sudo blkid
```

Die Ausgaben können persönliche Gerätekennungen und UUIDs enthalten; nur lokal verwenden. Nach eindeutiger Zuordnung und ausdrücklicher Löschfreigabe eine GPT-Tabelle und eine ext4-Partition auf der Daten-SSD anlegen, beginnend bei 1 MiB. Ein Beispiel für **ein zuvor geprüftes und freigegebenes** Gerät; Partitionierung und Formatierung löschen Daten:

```sh
sudo parted <DATEN-SSD-GERÄT> -- mklabel gpt
sudo parted <DATEN-SSD-GERÄT> -- mkpart primary ext4 1MiB 100%
sudo partprobe <DATEN-SSD-GERÄT>
lsblk -f <DATEN-SSD-GERÄT>
sudo mkfs.ext4 -L paperless-data <DATEN-SSD-PARTITION>
```

Die Partitionsbezeichnung aus `lsblk` übernehmen; Geräte- und Partitionsplatzhalter dürfen nicht auf die microSD oder das andere Laufwerk zeigen. Für ein bereits eingerichtetes Medium die UUID nur ermitteln, nicht neu formatieren. Das zusätzliche Laufwerk ebenso nach eigener Identitätsprüfung und Freigabe mit GPT und vier ext4-Partitionen vorbereiten: ungefähr **60 % Backup, 19 % A, 19 % B, 2 % Austausch**. Beispiel für das zuvor freigegebene zweite Gerät:

```sh
sudo parted <ZUSATZLAUFWERK> -- mklabel gpt && \
  sudo parted <ZUSATZLAUFWERK> -- mkpart primary ext4 1MiB 60% && \
  sudo parted <ZUSATZLAUFWERK> -- mkpart primary ext4 60% 79% && \
  sudo parted <ZUSATZLAUFWERK> -- mkpart primary ext4 79% 98% && \
  sudo parted <ZUSATZLAUFWERK> -- mkpart primary ext4 98% 100%
sudo partprobe <ZUSATZLAUFWERK>
lsblk -f <ZUSATZLAUFWERK>
```

Die vier Grenzen und Partitionsnamen vor dem nächsten Schritt anhand der Ausgabe einzeln prüfen. Nur die vier **neu angelegten, freigegebenen Partitionen** formatieren; die Platzhalter jeweils durch die ermittelten Partitionsgeräte ersetzen:

```sh
sudo mkfs.ext4 -L home-backup <BACKUP-PARTITION>
sudo mkfs.ext4 -L home-a <PARTITION-A>
sudo mkfs.ext4 -L home-b <PARTITION-B>
sudo mkfs.ext4 -L home-exchange <AUSTAUSCH-PARTITION>
```

Kleine Abweichungen durch Partitionsausrichtung sind möglich. Details und Sicherheitsgrenzen: [Datenträgeraufteilung](05-backup-und-restore.md#implementierungsstatus).

Vor dem ersten Einhängen die Mountpunkte anlegen. Die vier leeren Verzeichnisse des zusätzlichen Laufwerks gemäß [Mountschutz](05-backup-und-restore.md#netzlaufwerke-und-mountschutz) **vor dem Mounten** root-eigen mit Modus `000` und `chattr +i` gegen Ersatzschreibzugriffe schützen. Niemals `chattr` unbesehen auf einem bereits eingehängten Datenverzeichnis ausführen. Die Mountpunkte für die Beispiele sind:

```text
/srv/home-server             Daten-SSD
/mnt/paperless-backup        Backup-Partition
/srv/shares/benutzer-a       persönliches Laufwerk A
/srv/shares/benutzer-b       persönliches Laufwerk B
/srv/shares/austausch        Austausch
```

Den Mountpunkt der Daten-SSD auf einem neuen System ebenfalls anlegen; bei bereits vorhandenem Mount oder Verzeichnis zunächst dessen Inhalt und Zuordnung prüfen und nichts überschreiben:

```sh
if findmnt -rn -M /srv/home-server >/dev/null || sudo test -e /srv/home-server; then
  echo 'Daten-Mountpunkt vorhanden: manuell prüfen.'
else
  sudo install -d -m 755 /srv/home-server
fi
```

Nur auf einem neuen System, wenn alle vier Verzeichnisse des zusätzlichen Laufwerks noch nicht existieren und keines davon ein Mountpoint ist, können sie mit folgendem Block angelegt und geschützt werden. Der Block bricht bei einem vorhandenen Verzeichnis oder Mount ab:

```sh
(
  set -eu
  for ziel in /mnt/paperless-backup /srv/shares/benutzer-a /srv/shares/benutzer-b /srv/shares/austausch; do
    if sudo test -e "$ziel" || findmnt -rn -M "$ziel" >/dev/null; then
      echo "Vorhandenes Ziel: manuell prüfen; Abbruch."
      exit 1
    fi
  done
  sudo install -d -m 755 /srv/shares
  sudo install -d -m 000 /mnt/paperless-backup /srv/shares/benutzer-a /srv/shares/benutzer-b /srv/shares/austausch
  sudo chattr +i /mnt/paperless-backup /srv/shares/benutzer-a /srv/shares/benutzer-b /srv/shares/austausch
)
```

Für jede Partition die eigene UUID mit `sudo blkid <PARTITION>` ermitteln und lokal in `/etc/fstab` eintragen. Das Repository-Beispiel und geeignete `nofail`-/Timeout-Optionen stehen unter [Host](../core/host/README.md#wiederherstellung-des-datenmounts) und [Backup](05-backup-und-restore.md#netzlaufwerke-und-mountschutz). Für die Daten-SSD etwa:

```fstab
UUID=<DATEN-SSD-UUID> /srv/home-server ext4 defaults,nofail,x-systemd.device-timeout=10s 0 2
```

Nach sorgfältiger Prüfung `sudo systemctl daemon-reload` und gezielt `sudo mount <MOUNTPOINT>` für jeden vorbereiteten Mount ausführen. Mit `findmnt -M <MOUNTPOINT> -o SOURCE,FSTYPE,UUID,TARGET` jeden Eintrag mit dem zuvor ermittelten Datenträger vergleichen. **Erfolg:** fünf richtige ext4-Mounts zusätzlich zur Systemkarte. Bei fehlendem oder falschem Mount nicht fortfahren und keine Anwendungsdaten in das darunterliegende Verzeichnis schreiben.

## 4. Mountschutz, Docker und Containerd

**Ziel:** Docker und speicherabhängige Dienste starten nur mit der erwarteten Daten-SSD; Dateifreigaben prüfen zusätzlich ihre eigene Partition.

1. Falls noch nicht vorhanden, das root-eigene Verzeichnis für lokale Prüfhelfer mit `sudo install -d -m 755 /usr/local/libexec` anlegen. Den UUID-Prüfhelfer `/usr/local/libexec/check-home-server-mount` nach dem konkreten [Beispiel in der Docker-Anleitung](../core/docker/README.md#betrieb-und-prüfung) anlegen; darin `UUID-DER-SSD` durch die lokal verifizierte UUID ersetzen. Root-eigen und ausführbar machen. Die dort beschriebenen `RequiresMountsFor`, `BindsTo`, `After` und `ExecStartPre`-Drop-ins für Docker **und** Containerd einrichten.
2. Vor der Docker-Paketinstallation Dienste maskieren. Docker Engine, Containerd und Compose anhand der [offiziellen Debian-Anleitung](https://docs.docker.com/engine/install/debian/) installieren. Getestete Referenz: Docker 29.10.2, Compose 5.8.1 und Containerd 2.4.3; Paketstände können abweichen. Docker-Datenwurzel auf `/srv/home-server/docker` und Containerd-Root auf `/srv/home-server/containerd` setzen, wie in der Modulbeschreibung angegeben. Eine bestehende Konfiguration vorher sichern und nicht ungeprüft überschreiben.
3. Die vier zusätzlichen UUIDs und Pfade in der root-geschützten Datei `/etc/paperless-backup/mounts.conf` hinterlegen und den vorhandenen Prüfhelfer installieren. Auf einem neuen System zunächst mit `sudo test ! -e /etc/paperless-backup` prüfen, dass der Konfigurationsordner noch nicht existiert; nur dann `sudo install -d -m 700 /etc/paperless-backup` ausführen. Die Datei mit `sudoedit /etc/paperless-backup/mounts.conf` erstellen und anschließend `sudo chmod 600 /etc/paperless-backup/mounts.conf` ausführen. Bestehende Dateien vorher prüfen und nicht überschreiben. Für die oben genannten Beispielpfade lautet der Inhalt nach Einsetzen der **eigenen** Werte:

   ```sh
   BACKUP_UUID='<BACKUP-UUID>'
   SHARE_A_UUID='<LAUFWERK-A-UUID>'
   SHARE_B_UUID='<LAUFWERK-B-UUID>'
   SHARE_COMMON_UUID='<AUSTAUSCH-UUID>'
   SHARE_A_PATH='/srv/shares/benutzer-a'
   SHARE_B_PATH='/srv/shares/benutzer-b'
   SHARE_COMMON_PATH='/srv/shares/austausch'
   ```

   Die Datei wird vom Sicherungsskript als Shell-Konfiguration gelesen; nur die vorgesehenen einfachen Werte eintragen, keine Befehle. Die UUID-Werte bleiben lokal. Den Prüfhelfer aus der Projektkopie installieren:

   ```sh
   sudo install -m 755 core/host/check-share-mount /usr/local/libexec/check-share-mount
   ```

   Die genaue Datei und die Freigabeprüfung stehen unter [Netzlaufwerke und Mountschutz](05-backup-und-restore.md#netzlaufwerke-und-mountschutz). Dort müssen die eigenen UUIDs und Pfade eingetragen werden, bevor die Freigaben aktiviert werden.
4. Nach Kontrolle der Konfiguration Dienste gemäß [Docker-Anleitung](../core/docker/README.md) freigeben und starten. Anschließend prüfen:

   ```sh
   sudo /usr/local/libexec/check-home-server-mount
   systemctl is-active docker containerd
   sudo docker info --format '{{.DockerRootDir}}'
   sudo docker compose version
   ```

**Erfolg:** UUID-Prüfung ist erfolgreich, beide Dienste sind aktiv und Docker meldet seine Datenwurzel auf der Daten-SSD. Bei Fehlern zuerst Mount und UUID prüfen; die Schutzprüfung nicht umgehen. Der physische Ausfalltest der Referenz-SSD ist früher dokumentiert, ein vollständiger Neuaufbau nicht.

## 5. Tailscale und privates HTTPS vorbereiten

**Ziel:** zwei getrennte Identitäten, restriktiver Zugang und keine öffentliche Anwendungsfreigabe. Tailscale wird als Hostdienst anhand der [Linux-Installation](https://tailscale.com/docs/install/linux) installiert und mit `sudo tailscale up` an das eigene Tailnet angemeldet. In der Administrationskonsole das zweite persönliche Konto als reguläres Mitglied und beide Geräte administrativ freigeben. MFA für die Administration verwenden; für das zweite Konto empfohlen. Den Geräte-Schlüsselablauf entsprechend der eigenen Entscheidung verwalten. Keine Tokens oder Einladungslinks in Git speichern.

Vor Freigabe der Anwendungen die vorhandene Tailnet-Policy prüfen und nur die benötigten Ziele und Ports erlauben: für beide persönlichen Identitäten HTTPS zum Server; SSH nur für das ausdrücklich berechtigte Administrationsgerät. Weitere Geräte und Dienste nur gezielt freigeben. Die tatsächlichen Identitäten und Gerätekennungen in der eigenen Konsole bestimmen; keine fremden Beispielwerte übernehmen. Die [Grants-Dokumentation](https://tailscale.com/docs/reference/syntax/grants) und [Fernzugriff](06-fernzugriff.md) erläutern die Syntax. Der Betreiber bestätigt die Einrichtung beider Referenzzugänge; die vollständige aktuelle Policy wurde zuletzt nicht unabhängig eingesehen.

```sh
systemctl is-active tailscaled
tailscale status
sudo tailscale serve status
```

Die Ausgaben enthalten private Geräte- und Tailnet-Daten und bleiben lokal. **Erfolg:** Dienst aktiv, eigener Knoten angemeldet und die beabsichtigten Geräte administrativ freigegeben. HTTPS-Serve wird in Schritt 6 nach Start von Paperless ergänzt. Dabei können Geräte- und Tailnet-DNS-Name in öffentlichen Zertifikatstransparenz-Logs erscheinen. Funnel nicht aktivieren. Der Pi kündigte beim letzten Referenzabgleich keine Subnetzroute an; der konkrete Zugang zu weiteren Heimgeräten muss lokal geklärt werden und darf nicht als pauschale LAN-Freigabe geraten werden.

## 6. Paperless, PostgreSQL und Broker installieren

**Ziel:** nur privates HTTPS, lokale Anwendungsdaten und ein separates Administrationskonto. Voraussetzungen: verifizierte Daten-SSD, Docker und Tailnet.

1. Ein nichtadministratives lokales Dienstkonto für die Dateieigentümerschaft wählen oder auf einem neuen System anlegen. Beispiel: zwei lokal freie numerische Kennungen oberhalb der Systemkonten mit `getent passwd <FREIE-UID>` und `getent group <FREIE-GID>` prüfen. Auch `getent passwd paperless-data` und `getent group paperless-data` prüfen. Wenn eine Ausgabe erscheint, andere Kennungen beziehungsweise einen anderen Namen wählen. Der folgende Ablauf ist nur für ein neues, noch nicht vorhandenes Konto gedacht:

   ```sh
   sudo groupadd --gid <FREIE-GID> paperless-data && \
     sudo useradd --uid <FREIE-UID> --gid paperless-data --no-create-home --shell /usr/sbin/nologin paperless-data
   id paperless-data
   ```

   UID und GID für `.env` und Verzeichnisrechte notieren. Sie sind lokale Werte; der technische Name `paperless-data` ist ein neutrales Beispiel. Vorhandene Konten niemals ohne Prüfung neu anlegen oder umstellen.
2. Die Compose-Datei und Beispielumgebung **aus der Projektkopie** bereitstellen. Der Block ist nur für einen neuen Projektordner gedacht und bricht bei einem bereits vorhandenen Ordner ab:

   ```sh
   if ! sudo /usr/local/libexec/check-home-server-mount; then
       echo 'Daten-SSD nicht verifiziert: Abbruch.'
   elif sudo test -e /srv/home-server/paperless; then
       echo 'Vorhandene Installation: Abbruch, nichts überschrieben.'
   else
       sudo install -d -m 755 /srv/home-server/paperless
       sudo install -m 644 modules/paperless/docker-compose.yml /srv/home-server/paperless/docker-compose.yml
       sudo install -m 600 modules/paperless/.env.example /srv/home-server/paperless/.env
       sudo install -d -o paperless-data -g paperless-data -m 750 /srv/home-server/paperless/consume /srv/home-server/paperless/export
   fi
   ```

3. Mit `sudoedit /srv/home-server/paperless/.env` die eigene private HTTPS-Adresse **ohne abschließenden Schrägstrich**, zwei verschiedene starke Zufallsgeheimnisse und die für Paperless vorgesehenen unprivilegierten `USERMAP_UID`/`USERMAP_GID` lokal eintragen. IDs mit `id paperless-data` ermitteln; bei einem anderen Dienstkonto die Verzeichnisbesitzer entsprechend anpassen. Die `.env` bleibt root-geschützt; Passwörter weder in Befehlsargumenten noch im Repository speichern. Das Beispiel setzt Paperless 3.6.2; PostgreSQL 18.7 und Valkey 9.2.2 waren die tatsächlich geprüften Versionen. Die Compose-Tags für PostgreSQL und Valkey legen nur die Hauptversion fest; ein späterer Pull kann eine andere Unterversion liefern.
4. Das Compose-Projekt mit der lokalen `.env` prüfen und starten:

   ```sh
   sudo docker compose --project-directory /srv/home-server/paperless config --quiet && \
     sudo docker compose --project-directory /srv/home-server/paperless pull && \
     sudo docker compose --project-directory /srv/home-server/paperless up -d
   sudo docker compose --project-directory /srv/home-server/paperless ps
   ```

   Das vorhandene Compose bindet Paperless nur an den lokalen Loopback-Port; Datenbank und Broker veröffentlichen keinen Port. Bei ungesunden Containern zunächst Mount, Berechtigungen und lokale Konfiguration prüfen. Logs können vertrauliche Daten enthalten und bleiben lokal.
5. In der Tailscale-Konsole HTTPS für das eigene Tailnet erlauben und auf dem Pi die **bestehende** Serve-Konfiguration vorher prüfen. Den zweiten Befehl nur ausführen, wenn die Wurzelroute noch nicht für einen anderen Dienst belegt ist; er würde diese Route ersetzen:

   ```sh
   sudo tailscale serve status
   sudo tailscale serve --bg --set-path=/ http://127.0.0.1:8000
   sudo tailscale serve status
   ```

   Bestehende Routen nicht zurücksetzen. Vom zugelassenen Gerät die eigene private HTTPS-Adresse öffnen und die Zertifikatsprüfung beachten. **Erfolg:** Paperless-Anmeldeseite über privates HTTPS; keine öffentliche Funnel-Freigabe. Weitere Hinweise und der lokale SSH-Tunnel stehen in [Paperless](../modules/paperless/README.md) und [HTTPS](../core/reverse-proxy/README.md).
6. Das technische Administratorkonto interaktiv **unter der Paperless-Dienstkennung** anlegen. Verwaltungsprozesse, die Dokumente oder den Suchindex verändern, nicht als Container-Root ausführen; sonst können falsche Dateieigentümer entstehen:

   ```sh
   sudo docker compose --project-directory /srv/home-server/paperless exec --user paperless webserver python manage.py createsuperuser
   ```

   Das selbst gewählte Passwort nur lokal eingeben und sicher aufbewahren. Für den normalen Betrieb bleibt die native Paperless-Anmeldung nach Tailscale erhalten; Remote User und automatisches SSO sind nicht erforderlich.

## 7. Persönliche Konten und Berechtigungen

**Ziel:** zwei eigenständige Konten ohne Administrationsstatus. Als technische Administration in Paperless unter **Einstellungen → Benutzer und Gruppen** zwei Benutzer anlegen; beide wählen ihre Passwörter selbst. Das Administratorkonto bleibt getrennt.

Die [Berechtigungsmatrix](04-dokumentenverwaltung.md#persönliche-metadaten-und-berechtigungen) beschreibt die Modellrechte: Anzeigen, Anlegen, Ändern und Löschen eigener Dokumente, Tags, Korrespondenten, Dokumenttypen und Ansichten; Eigentümer und Objektfreigaben begrenzen den Zugriff auf konkrete Objekte. Für eigene Oberflächeneinstellungen wird `documents.add_uisettings` benötigt. Die Referenz gewährt nach Betreiberentscheidung außerdem `auth.view_user`, `auth.view_group` sowie Lese- und Quittierrechte für Aufgaben. **Auswirkung:** Konten sehen Benutzer- und Gruppeninformationen sowie eigene und nicht zugeordnete Aufgaben; letztere können Scanner-Dateinamen enthalten und von beiden quittiert werden. Keine Benutzer-, Gruppen-, Workflow- oder Systemadministration vergeben.

Den Posteingangstag administrativ anlegen, als Posteingangstag markieren und beiden Konten gezielt lesend freigeben. Die persönlichen Konten müssen ihn ohne zusätzliche Änderungsrechte verwenden können. Vor realen Dokumenten mit je einem synthetischen Testdokument prüfen: eigenes Dokument sichtbar, fremdes privates Dokument nicht sichtbar, keine automatische gemeinsame Freigabe. Neue gemeinsame Metadaten nur gezielt freigeben.

## 8. Scanner und Import

**Allgemein:** Zwei Unterordner innerhalb von `/srv/home-server/paperless/consume` für die persönlichen Profile anlegen und für die Paperless-Dienstkennung beschreibbar machen. Nur auf einem neuen System und nach erfolgreicher Mountprüfung, wenn beide Ordner noch nicht existieren, beispielsweise:

```sh
if ! sudo /usr/local/libexec/check-home-server-mount; then
    echo 'Daten-SSD nicht verifiziert: Abbruch.'
elif sudo test -e /srv/home-server/paperless/consume/benutzer-a || sudo test -e /srv/home-server/paperless/consume/benutzer-b; then
    echo 'Mindestens ein Importordner existiert: manuell prüfen.'
else
    sudo install -d -o paperless-data -g paperless-data -m 700 /srv/home-server/paperless/consume/benutzer-a /srv/home-server/paperless/consume/benutzer-b
fi
```

Bei anderem Dienstkonto Besitzer und Gruppe entsprechend ersetzen. In Paperless vier native Workflows gemäß [Importregeln](04-dokumentenverwaltung.md#importregeln) einrichten: zwei administrative Auffangregeln in Reihenfolge 0 und 1 und je eine Profilregel danach. Die Platzhalter in den Containerpfaden müssen zu den tatsächlich angelegten Unterordnern passen. Wenn beide Auffangregeln gleichzeitig ausfallen und keine Profilregel greift, ist ein eigentümerloser Import möglich.

Samba und ein separates technisches Scannerkonto gemäß [Scanneranleitung](03-scanner.md#samba-und-ssd-schutz) einrichten. Die zwei Scannerfreigaben zeigen nur auf den jeweiligen Importunterordner. SMB2 oder höher, Authentifizierung, keine Gäste und den dokumentierten SSD-Mountschutz für `smbd` verwenden. Das Scannerkonto bekommt keinen Zugriff auf Archiv, Backup oder allgemeine Netzlaufwerke. Scannerprofil und SMB-Passwort nur lokal im Gerät konfigurieren. Die Profilwahl ordnet zu, authentifiziert aber keine Person.

**Epson-Referenzmodell:** Im [Handbuch zum ES-590W](https://download4.epson.biz/sec_pubs/es-590w/useg/de/) sind Web Config, Kontakte und Voreinstellungen beschrieben. Zwei SMB-Kontakte auf die eigenen Freigaben und zwei Profile mit mehrseitigem PDF, 300 dpi, Duplex, automatischem Format, Leerseitenüberspringen und Doppeleinzugserkennung einrichten. WLAN beibehalten; die USB-Speicherfunktion für den Notfall sichtbar lassen. Andere Geräte können andere Menüs und Fähigkeiten haben und sind nicht als getestet anzusehen.

**Erfolg:** Je ein ausschließlich synthetischer Scan wird über das passende Profil importiert, dem richtigen Konto zugeordnet und per OCR-Suche gefunden; das andere Konto kann ihn nicht öffnen. Frühere Referenztests und der USB-Notfallbetrieb sind in der [Scanneranleitung](03-scanner.md) dokumentiert. Scanner- und Alltagstests laufen im Betrieb und sind keine V1.0-Abschlusssperre.

## 9. Persönliche Netzlaufwerke und Austausch

**Ziel:** drei authentifizierte SMB-Freigaben auf den dafür vorgesehenen Partitionen. Die zwei persönlichen Freigaben erlauben jeweils nur dem zugehörigen Konto Lesen, Schreiben und Löschen; der Austausch erlaubt dies beiden Konten über eine gemeinsame Gruppe. Kein Gastzugang, kein SMB1. Das Scannerkonto darf keine der drei Freigaben verwenden.

Die [konkrete Berechtigungsmatrix und Einrichtungsfolge](05-backup-und-restore.md#netzlaufwerke-und-mountschutz) verwenden: zwei unprivilegierte lokale System- und Samba-Konten, eine Austauschgruppe, persönliche Passwörter interaktiv mit `smbpasswd` setzen, optional benutzerfreundliche Samba-Namen über `username map` lokal zuordnen. In `/etc/paperless-backup/mounts.conf` die eigenen vier UUIDs und die drei eigenen Pfade eintragen; Datei root-eigen und geschützt halten. Jede Freigabe erhält den passenden `root preexec`-Aufruf von `check-share-mount` und `root preexec close = yes`. Die zwei bestehenden Scannerblöcke beibehalten. Die Samba-Bindung an die tatsächlich ermittelte lokale IPv4-Adresse ist im [Scannerbeispiel](03-scanner.md#samba-und-ssd-schutz) beschrieben; bei DHCP-Adressänderung Bindung und Scannerziele prüfen.

Beispiel für **neue**, noch nicht vorhandene lokale Konten: Mit `getent group share-exchange`, `getent passwd files-a`, `getent passwd files-b` und `sudo pdbedit -L` zuerst prüfen, dass weder die Gruppe noch die Linux- und Samba-Konten bereits vorhanden sind. Die Ausgabe von `pdbedit` bleibt lokal. Nur dann die Konten anlegen und für jedes ein eigenes Passwort interaktiv setzen:

```sh
(
  set -e
  if getent group share-exchange >/dev/null || getent passwd files-a >/dev/null || getent passwd files-b >/dev/null; then
    echo 'Gruppe oder Konto existiert bereits: Abbruch.'
    exit 1
  fi
  sudo groupadd --system share-exchange
  sudo useradd --system --gid share-exchange --no-create-home --shell /usr/sbin/nologin files-a
  sudo useradd --system --gid share-exchange --no-create-home --shell /usr/sbin/nologin files-b
  sudo smbpasswd -a files-a
  sudo smbpasswd -a files-b
)
```

Die beiden persönlichen Anmeldenamen können über eine root-geschützte `/etc/samba/username.map` lokal zugeordnet werden, beispielsweise `files-a = benutzer-a` und `files-b = benutzer-b`; die Zeilen enthalten keine Passwörter. Im bestehenden `[global]`-Block von Samba `username map = /etc/samba/username.map` ergänzen. Bestehende Samba-Konfiguration vorher sichern und nicht durch einen zweiten `[global]`-Block ersetzen.

Nur auf den **korrekt eingehängten, neu vorbereiteten** Share-Partitionen nach erfolgreicher UUID-Prüfung die Wurzelrechte setzen. Diese Befehle ändern Eigentümer beziehungsweise Rechte und dürfen nicht ungeprüft auf vorhandene Daten angewendet werden:

```sh
sudo /usr/local/libexec/check-share-mount a && \
  sudo chown files-a:share-exchange /srv/shares/benutzer-a && \
  sudo chmod 700 /srv/shares/benutzer-a
sudo /usr/local/libexec/check-share-mount b && \
  sudo chown files-b:share-exchange /srv/shares/benutzer-b && \
  sudo chmod 700 /srv/shares/benutzer-b
sudo /usr/local/libexec/check-share-mount exchange && \
  sudo chown root:share-exchange /srv/shares/austausch && \
  sudo chmod 2770 /srv/shares/austausch
```

Die folgenden drei Blöcke nach Sicherung der vorhandenen Datei in `/etc/samba/smb.conf` **ergänzen**; die Scannerblöcke und den vorhandenen `[global]`-Block beibehalten. Die Pfade, Konten und Freigabenamen sind neutrale Beispiele und müssen zu den tatsächlich eingerichteten Werten passen:

```ini
[persoenlich-a]
    path = /srv/shares/benutzer-a
    valid users = files-a
    read only = no
    guest ok = no
    create mask = 0600
    directory mask = 0700
    root preexec = /usr/local/libexec/check-share-mount a
    root preexec close = yes
    hide files = /lost+found/

[persoenlich-b]
    path = /srv/shares/benutzer-b
    valid users = files-b
    read only = no
    guest ok = no
    create mask = 0600
    directory mask = 0700
    root preexec = /usr/local/libexec/check-share-mount b
    root preexec close = yes
    hide files = /lost+found/

[austausch]
    path = /srv/shares/austausch
    valid users = @share-exchange
    force group = share-exchange
    read only = no
    guest ok = no
    create mask = 0660
    force create mode = 0660
    directory mask = 2770
    force directory mode = 2770
    root preexec = /usr/local/libexec/check-share-mount exchange
    root preexec close = yes
    hide files = /lost+found/
```

```sh
sudo /usr/local/libexec/check-share-mount a
sudo /usr/local/libexec/check-share-mount b
sudo /usr/local/libexec/check-share-mount exchange
sudo testparm -s && sudo systemctl reload smbd
systemctl is-active smbd
```

`testparm` kann lokale Netz- und Freigabenamen ausgeben; Ausgabe nicht veröffentlichen. Nach Prüfung vom eigenen Windows-Rechner im Explorer `\\<LOKALE-SERVER-ADRESSE>\<FREIGABE>` öffnen und bei Bedarf über **Dieser PC → Netzlaufwerk verbinden** einbinden. Persönliche Samba-Anmeldenamen und Passwörter werden lokal eingegeben. Die Referenzfreigaben lauschen im lokalen Netz; ein Zugriff über Tailscale erfordert einen dafür tatsächlich eingerichteten und gezielt freigegebenen Zugangsweg. Nicht voraussetzen, dass die Samba-Bindung automatisch auch auf der Tailscale-Schnittstelle lauscht.

**Erfolg:** Mit synthetischen Dateien die eigene Freigabe und den Austausch lesen, schreiben, ändern und löschen; das jeweils andere persönliche Laufwerk und das Scannerkonto werden abgewiesen. Das `lost+found`-Verzeichnis kann ausgeblendet werden, ohne seine Rechte zu verändern.

## 10. Samba-Passwortseite und lokales Backup

**Ziel:** vorhandene persönliche Samba-Passwörter über privates HTTPS änderbar machen und Paperless regelmäßig lokal sichern. Die [Passwortseite](../modules/samba-password/README.md) auf der Daten-SSD einrichten. Ihre lokale `.env` enthält die eigenen erlaubten Samba-Namen und die private HTTPS-Origin, keine Passwörter. Den unprivilegierten Container gemäß Modulbeschreibung bauen; anschließend **nur ergänzend** die private Serve-Route `/netzlaufwerk-passwort/` einrichten und bestehende Routen kontrollieren. Das bisherige Samba-Passwort ist bei jeder Änderung erforderlich.

**Wichtig für den Nachbau:** Das vorhandene [Backupskript](../modules/paperless/scripts/backup.sh) erwartet neben Paperless auch die installierten Dateien und die `.env` der Samba-Passwortseite unter dem in der [Backupanleitung](05-backup-und-restore.md#lokales-backup-und-betrieb) beschriebenen Pfad. Ohne diese Dateien bricht es vor dem Export ab. Nicht durch Auskommentieren der Prüfung umgehen.

Restic und die in der Backupanleitung genannten Pakete installieren. Ein starkes Wiederherstellungsgeheimnis unabhängig von beiden Datenträgern sicher aufbewahren und anschließend interaktiv lokal eingeben. Der folgende Befehl legt nur auf einem neuen System eine root-geschützte Datei an und überschreibt keine vorhandene Schlüsseldatei. Keine Schlüssel in Git oder Chat eingeben.

```sh
sudo apt install -y --no-install-recommends restic tdb-tools acl
sudo bash -c 'set -o noclobber; umask 077; test ! -e /etc/paperless-backup/restic-password || exit 1; read -rs -p "Restic-Schlüssel: " key; printf "\n"; test -n "$key" || exit 1; printf "%s\n" "$key" > /etc/paperless-backup/restic-password; unset key'
```

Das leere Restic-Repository **nur auf dem eindeutig geprüften Backup-Mount** initialisieren; niemals ein bestehendes Repository überschreiben. Die zuvor in `mounts.conf` eingetragene eigene UUID muss mit dem eingebundenen ext4-Dateisystem übereinstimmen:

```sh
sudo bash -c 'set -eu; . /etc/paperless-backup/mounts.conf; test "$(findmnt -rn -M /mnt/paperless-backup -o UUID,FSTYPE)" = "$BACKUP_UUID ext4"; test ! -e /mnt/paperless-backup/restic-repository; restic -r /mnt/paperless-backup/restic-repository --password-file /etc/paperless-backup/restic-password init'
```

Bei einem Fehler Mount und UUID prüfen; kein bestehendes Repository löschen. Danach Backupskript, Restorehelfer, systemd-Timer und lokale Überwachung wie in [Backup und Wiederherstellung](05-backup-und-restore.md#lokales-backup-und-betrieb) installieren.

```sh
sudo /usr/local/libexec/check-home-server-mount
systemctl is-active paperless-backup.timer home-server-check.timer
sudo systemctl status paperless-backup.service --no-pager
```

Für eine erste Sicherung ausschließlich mit synthetischen Dokumenten einen geeigneten Wartungszeitpunkt wählen und `sudo /usr/local/sbin/paperless-backup routine` ausführen. Das Skript stoppt Paperless-Dienste kurzzeitig, prüft leere Importordner und Aufgabenwarteschlange und erstellt nach UUID-, Platz- und Schreibprüfung den Export und den Restic-Snapshot. Danach den Status und die Wiederanlaufmeldungen kontrollieren. Nach größeren Scan-Sitzungen und vor Updates zusätzlich manuell sichern. Ein isolierter synthetischer Paperless-Restore ist für die Referenz dokumentiert; die Schritte stehen unter [Wiederherstellung](05-backup-und-restore.md#wiederherstellung-und-erneute-abnahme).

**Sicherungsumfang:** Paperless-Export und ausgewählte lokale Host-/Samba-Konfiguration werden verschlüsselt gesichert. Die drei allgemeinen Netzlaufwerke und KI-Ergebnisse sind nicht enthalten; diese Laufwerke und das lokale Backup teilen sich ein physisches Gerät. Eine zusätzliche unabhängige Kopie, ein vollständiger Host-Neuaufbau und ein gesonderter KI-Backup-Nachweis sind keine V1.0-Voraussetzung. Der letzte Sicherungsstand und diese Risiken müssen dennoch im Betrieb kontrolliert werden. Restic 0.14 kann auch bei unverändertem Bestand einen weiteren deduplizierten Snapshot anlegen.

## 11. Abschluss und typische Fehler

1. Beide persönlichen Konten nacheinander über die private HTTPS-Adresse anmelden. Synthetische Dokumente, Eigentümer, Posteingang, OCR-Suche und gezielte Freigaben prüfen; keine echten Dokumente oder Anmeldedaten veröffentlichen.
2. Prüfen, dass Datenbank und Broker keine veröffentlichten Ports haben, Paperless nur lokal gebunden ist und Serve kein Funnel verwendet. Den lokalen administrativen SSH-Notfallzugang separat erhalten. Frühere konkrete Referenztests stehen in [Sicherheit](../core/security/README.md) und [Paperless](../modules/paperless/README.md).
3. Bei Scannerfehlern zuerst WLAN, lokal erreichbare Serveradresse, SMB-Konto und die beiden Mountprüfungen kontrollieren. Bei fehlender Daten-SSD oder fehlender Share-Partition nicht auf die microSD ausweichen. Bei VPN-Ausfall kann der Administrator den lokalen SSH-Tunnel verwenden; alternativ lässt sich am Scanner auf einen USB-Stick scannen und die Datei später bewusst mit dem richtigen Paperless-Konto hochladen.
4. Bei Backupfehlern `sudo systemctl status paperless-backup.service` und das lokale Journal prüfen; keine vertraulichen Logzeilen veröffentlichen. Mount, UUID, freien Platz und Wiederanlauf von Paperless kontrollieren. Der letzte erfolgreiche Stand ersetzt keine spätere Sicherung.
5. Die [Benutzeranleitung](anleitung-paperless-zugang.md), [Administration](07-administration.md), [Wiederherstellung](05-backup-und-restore.md) sowie die Grenzen der [Importregeln](04-dokumentenverwaltung.md#importregeln) durchgehen. Der Betreiber hat das unabhängige V1.0-Abschlussreview durchgeführt. Scanner- und Alltagstests laufen im Betrieb; den Stand des [KI-Moduls](../modules/paperless-ki/README.md) und die bestätigten Fernzugriffstests dokumentiert das abgeschlossene Issue #10.

## 12. Ergänzende Module

Die [Paperless-KI](../modules/paperless-ki/README.md) auf dem Pi und den
[Wachhalte-Helfer](../modules/paperless-ki/windows/README.md) auf dem
Windows-Modellrechner gemäß ihren Anleitungen einrichten. Für Dateien,
Kalender und Kontakte anschließend [Nextcloud](../modules/nextcloud/README.md)
installieren; für Android und DAVx⁵ dient die [Benutzeranleitung](../modules/nextcloud/BENUTZUNG.md).

Nach Einrichtung der bestehenden Netzlaufwerke und von Nextcloud kann das
[Jellyfin-Modul](../modules/jellyfin/README.md) ergänzt werden. Seine Anleitung
beschreibt die gemeinsame Musikablage auf der Daten-SSD, Mountschutz, den
Nextcloud-Zugang, die private HTTPS-Route und die DLNA-Einrichtung. Die
Referenzinstallation verwendet Jellyfin 12.4 und DLNA-Plugin 14; der Pioneer
wurde für die bestätigte Albumansicht und Wiedergabe per LAN verbunden. Andere
Receiver und WLAN-Erkennung sind nicht als erfolgreich getestet vorauszusetzen.
