# Docker Engine und Compose

**Status:** ARM64-Installation, Containertest, Mountschutz und frühere physische SSD-Ausfalltests sind dokumentiert. Weitere Der Betreiber bestätigte die Fernzugriffstests für V1.1; ein vollständiger Host-Neuaufbau ist keine V1.0-Voraussetzung.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Installation

1. [Host](../host/README.md) und [Sicherheit](../security/README.md) vorbereiten.
2. Docker Engine und Compose-Plugin passend zur Debian-Basis und arm64 nach der [offiziellen Debian-Anleitung](https://docs.docker.com/engine/install/debian/) installieren. Docker-Zugriff entspricht praktisch Root-Zugriff; nur Administratoren berechtigen.
3. Git und OpenSSL für Installation und lokale Secrets bereitstellen: `sudo apt install git openssl`.
4. Vor dem ersten Testcontainer Docker-Datenwurzel auf der verifizierten SSD unter `/srv/home-server/docker` konfigurieren; bei eingesetztem Containerd-Image-Store auch dessen belegte Speicherpfade auf der SSD sicherstellen. Systemd-Mountabhängigkeit und Mountpoint-/UUID-Prüfung für SSD-abhängige Dienste einrichten, sodass bei fehlender/falscher SSD kein Start und keine Schreibzugriffe auf die Systemkarte erfolgen. Konkrete Konfiguration und fehlendes Medium praktisch testen; keine ungetesteten Befehle produktiv freigeben.
5. `docker version` und `docker compose version` prüfen; Testcontainer ohne veröffentlichte Ports einsetzen und entfernen.
6. Pro Fachmodul aus dessen Verzeichnis arbeiten. Eigene Compose-Projektnamen, Netze, Volumes und lokale .env-Dateien; Module und bind-gemountete Arbeitsverzeichnisse auf der SSD. Keine gemeinsame pauschale Netzwerkfreigabe.

## Betrieb und Prüfung

Auf dem Referenzgerät wurden die offiziellen Debian-Bookworm-Paketquellen für arm64 verwendet: Docker Engine 29.10.2, Compose 5.8.1 und containerd 2.4.3. Docker und containerd waren während der Installation maskiert. Docker verwendet `/srv/home-server/docker`, containerd `/srv/home-server/containerd`. Beide systemd-Dienste besitzen `RequiresMountsFor=`, `BindsTo=` und `After=` für den SSD-Mount sowie eine `ExecStartPre`-Prüfung: genau ein Mount am Ziel und dessen UUID muss der lokal hinterlegten SSD-UUID entsprechen. Die UUID ist gerätespezifisch und wird nicht ins Repository übernommen. Der Docker-Socket ist nicht separat für den Systemstart aktiviert, läuft aber als Abhängigkeit des Docker-Dienstes.

Die lokale Konfiguration verwendet `/etc/docker/daemon.json` mit `{"data-root":"/srv/home-server/docker"}` und `/etc/containerd/config.toml` mit `version = 2` und `root = "/srv/home-server/containerd"`. Die Drop-ins `ssd.conf` für beide Dienste enthalten:

```ini
[Unit]
RequiresMountsFor=/srv/home-server
BindsTo=srv-home\x2dserver.mount
After=srv-home\x2dserver.mount

[Service]
ExecStartPre=/usr/local/libexec/check-home-server-mount
```

Die ausführbare Datei `/usr/local/libexec/check-home-server-mount` prüft die lokal festgelegte Dateisystem-UUID; `UUID-DER-SSD` muss bei einer Wiederherstellung durch die tatsächlich verifizierte UUID ersetzt werden:

```sh
#!/bin/sh
[ "$(findmnt -rn -M /srv/home-server -o TARGET | wc -l)" -eq 1 ] || exit 1
[ "$(findmnt -rn -M /srv/home-server -o UUID)" = "UUID-DER-SSD" ]
```

Die Konfiguration und Mountabhängigkeit sind nach Änderungen oder Neuinstallation erneut zu testen. Das Verzeichnis und die Prüfung gelten nicht automatisch für später eingerichtete Fachmodule.

Für einen Neuaufbau auf einem frischen Host zuerst den SSD-Mount wie in der [Host-Anleitung](../host/README.md) prüfen. Vor der Paketinstallation `sudo systemctl mask docker.service docker.socket containerd.service` ausführen. Anschließend die Docker-Paketquelle und die Pakete `docker-ce`, `docker-ce-cli`, `containerd.io` und `docker-compose-plugin` gemäß verlinkter offizieller Debian-Anleitung für arm64 einrichten. Das Maskieren verhindert ihren Start, bevor Speicherpfade und Sperren gesetzt sind.

Auf dem verifizierten Mount die Verzeichnisse `docker` und `containerd` anlegen; anschließend die oben beschriebenen Dateien sowie für **beide** Dienste je ein Drop-in unter `/etc/systemd/system/docker.service.d/ssd.conf` und `/etc/systemd/system/containerd.service.d/ssd.conf` erstellen. Die Prüfroutine root-eigen und ausführbar installieren und mit korrektem sowie fehlendem/falschem Mount testen. Danach `sudo systemctl daemon-reload`, `sudo systemctl unmask containerd.service docker.service docker.socket` und `sudo systemctl enable --now containerd.service docker.service` ausführen. `sudo docker info`, `sudo containerd config dump`, Mount-UUID und `systemctl status` kontrollieren, bevor ein Testcontainer gestartet wird. Den vollständigen Ablauf auf einem frisch installierten System einschließlich Ausfalltest noch unabhängig nachstellen; einzelne Schritte ersetzen keine Wiederherstellungsabnahme.

Ein kurzlebiger `hello-world`-Container ohne Portfreigabe startete erfolgreich; danach lagen Docker- und containerd-Daten auf der SSD. Nach einem Neustart mit SSD liefen beide Dienste und der UUID-Test war erfolgreich. In einem isolierten Mount-Namespace lehnte die Prüfroutine einen fehlenden und einen überlagerten Mount ab. Zusätzlich verweigerten beide gestoppten Dienste den Start, während der SSD-Mount vorübergehend mit einem tmpfs überlagert war; nach Entfernen des tmpfs liefen beide wieder. Nach einem Start mit physisch abgezogener SSD waren beide Dienste inaktiv; explizite Startversuche scheiterten an der Mountabhängigkeit und das darunterliegende Verzeichnis blieb leer. Ein Test mit einer ausgetauschten SSD steht noch aus. Frühere gemeinsame Prüfungen von Docker, Host-Firewall und Tailscale mit ihren Grenzen stehen unter [Sicherheit](../security/README.md). Containerd meldet beim Auslesen der Konfiguration eine Migration des verwendeten Formats Version 2; Funktion und spätere Updateverträglichkeit weiter prüfen.

**Containerd-Format:** Version 2 wird von der installierten Version 2.4.3 gelesen und beim Start intern auf Format 4 migriert; die Datei bleibt unverändert. Laut [containerd-Kompatibilitätsangaben](https://github.com/containerd/containerd/blob/main/RELEASES.md#daemon-configuration) werden frühere Formate migriert, während Format 4 mindestens containerd 2.3 benötigt. Die kleine bestehende Konfiguration bleibt deshalb vorerst auf Version 2, um Rollbacks nicht unnötig einzuschränken. Vor künftigen Updates Versionshinweise, effektive Konfiguration und Mountabhängigkeit prüfen; ein zukünftiges Update wurde damit nicht praktisch getestet.

Vor Updates Backup, Release Notes und Versionen prüfen. Keine unkontrollierten Hauptversionswechsel. Docker-Portpublikation zusammen mit Host-/Tailscale-Firewall testen; [Docker Firewall](https://docs.docker.com/engine/network/packet-filtering-firewalls/). Keine ungewollt veröffentlichten Ports oder privilegierten Container. Konfiguration, Images/Versionen und persistente Daten je Modul sichern; nicht Container-Laufzeitdaten als Backup betrachten.
