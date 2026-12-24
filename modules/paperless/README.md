# Paperless-ngx

**Status:** Testinstallation auf dem Raspberry Pi mit ausschließlich synthetischen Dokumenten. Keine Freigabe für echte Dokumente: Rechte-, Backup- und Restore-Grundabnahme stehen aus.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md). Umgesetzt wurden Paperless-ngx 3.6.2, PostgreSQL 18.7 und Valkey 9.2.2 mit Docker Compose. Auf dem Referenzsystem liegt das Projektverzeichnis unter `/srv/home-server/paperless`; `.env`, Import und Export liegen dort, Docker-Volumes und Containerd-Daten auf der SSD. Die Mountprüfung des Hosts verhindert den Start von Docker und containerd ohne die richtige SSD. Es wurden keine Ports für PostgreSQL oder Valkey veröffentlicht; Paperless ist nur an `127.0.0.1:8000` gebunden. Nach einem Neustart mit SSD waren beide zustandsbehafteten Dienste und Paperless wieder aktiv; der UUID-Test und HTTPS waren erfolgreich. Ein physischer SSD-Ausfalltest mit der neu installierten Anwendung steht noch aus.

Tailscale Serve stellt das Backend privat per HTTPS bereit. Auf dem Administrationslaptop wurden HTTPS und SSH über das Tailnet erreicht; direkter Zugriff auf Port 8000 über LAN und Tailnet war gesperrt. Bei gestopptem Tailscale gelang über einen lokalen SSH-Tunnel die native Anmeldung eines temporären technischen Testadministrators und ein authentifizierter API-Abruf. Das Testkonto und sein temporäres Passwort wurden danach entfernt. Die native Anmeldung des separaten technischen Administrators wurde ebenfalls erfolgreich geprüft. Die temporäre Initialpasswortdatei wurde nach bestätigter Passwortänderung gelöscht. Die automatische Remote-User-Anmeldung ist nicht aktiviert; Anmeldung erfolgt vorerst nativ. Ein unautorisierter API-Aufruf mit gefälschtem Identitätsheader wurde über Serve und direkt über Loopback mit HTTP 401 abgewiesen. Das ist keine Abnahme der späteren Remote-User-Konfiguration.

## Installation und Betrieb

Voraussetzungen sind ein verifizierter [SSD-Mount und Docker](../../core/docker/README.md), ein geschützter lokaler SSH-Zugang sowie Tailscale. Die folgenden Schritte beschreiben die Referenzeinrichtung; ein vollständiger Neuaufbau ist noch nicht praktisch abgenommen. Vor jedem Schreibvorgang die gerätespezifische UUID-Prüfung ausführen:

```sh
sudo /usr/local/libexec/check-home-server-mount
```

Die Compose-Datei und eine lokale Kopie von `.env.example` in ein geschütztes Projektverzeichnis auf der SSD legen; Import- und Exportverzeichnisse dort vorbereiten. In `.env` die private HTTPS-URL ohne abschließenden Schrägstrich, die gewünschten UID/GID sowie zwei unabhängige Zufallswerte für `POSTGRES_PASSWORD` und `PAPERLESS_SECRET_KEY` lokal setzen. Datei root-lesbar und nicht öffentlich halten (`chmod 600`); bestehende Geheimnisse nicht überschreiben. Die URL und Geheimnisse gehören nicht in Git. Tailscale Serve auf `http://127.0.0.1:8000` konfigurieren; Funnel nicht aktivieren. Beim Freischalten von HTTPS erscheinen Gerätename und Tailnet-DNS-Name dauerhaft in öffentlichen Zertifikatstransparenz-Logs; dafür war die ausdrückliche Freigabe des Betreibers erforderlich.

Im Projektverzeichnis mit administrativen Rechten `docker compose config --quiet`, `docker compose pull` und `docker compose up -d` ausführen. Anschließend `docker compose ps`, Mounts aller Volumes, die Loopback-Bindung und `tailscale serve status` prüfen. Ein separates technisches Administratorkonto mit `docker compose exec webserver createsuperuser` anlegen. Das selbst gewählte Passwort nicht in Git, Dokumentation oder Chat übernehmen. Für einen geschützten Notfallzugang kann das Backend über einen lokalen SSH-Tunnel erreicht werden. Kein normaler direkter LAN-Zugriff.

Updates erst nach erfolgreicher Sicherung und Prüfung der Release Notes; PostgreSQL-Hauptversionen benötigen eine geplante Migration. Die derzeit verwendeten Images für PostgreSQL und Valkey sind auf ihre Hauptversion, Paperless auf 3.6.2 festgelegt; vor jedem Pull die tatsächlich angebotenen Versionen prüfen. [Paperless Setup](https://docs.paperless-ngx.com/setup/) · [Konfiguration](https://docs.paperless-ngx.com/configuration/).

## Synthetische Tests und offene Rechte

Ein synthetisches PDF wurde importiert und ein definierter Begriff im OCR-Text und über die Suche gefunden. Mit zwei temporären normalen Testkonten wurden Eigentümerzugriff, Verweigerung von Detailansicht und Download für das andere Konto sowie die gezielte Freigabe von Detailansicht und Download geprüft; die Testkonten wurden gelöscht. Die Papierkorbfrist ist auf 90 Tage konfiguriert; Löschung und Wiederherstellung wurden noch nicht praktisch geprüft.

Wichtiger Befund: Paperless zeigte ein **eigentümerloses** Importdokument einem normalen Testkonto mit allgemeinem Leserecht. Deshalb wurde eine native Auffangregel für den Importordner eingerichtet: Bei „Consumption Started“ mit Quelle „Consume Folder“ weist sie zunächst das technische Administratorkonto als Eigentümer zu. Ein weiterer synthetischer Import erhielt diesen Eigentümer und war für ein normales Testkonto weder in der Liste noch über die direkte URL sichtbar; auch ein Dokument aus einem unerwarteten Unterordner erhielt den technischen Eigentümer und war nicht direkt sichtbar. Das ursprüngliche synthetische Dokument wurde ebenfalls dem technischen Konto zugeordnet. Dies ist ein Zwischenstand, keine vollständige Absicherung gegen jede fehlerhafte oder deaktivierte Workflow-Konfiguration.

Vor Scanbetrieb müssen native, deterministische Regeln für beide konkreten Eingangsordner und Benutzer eingerichtet und deren Reihenfolge gegenüber der Auffangregel getestet werden. Auch weitere falsche Ordner, fehlende oder deaktivierte Regeln, Web-Uploads, kontobezogene Suche, Papierkorb und Wiederherstellung sowie Rechte nach Restore praktisch prüfen. Noch sind keine persönlichen Paperless-Konten oder Scannerfreigaben eingerichtet. Weitere Prüfungen für die zurückgestellte zweite Tailscale-Identität bleiben offen.

## Backup und Wiederherstellung

Ein Backup und dessen Wiederherstellung sind noch nicht abgenommen. [Paperless-Sicherung](../../docs/05-backup-und-restore.md) und [Backup-Übersicht](../../backup/README.md) beschreiben den geplanten Weg; `scripts/backup.sh` und `scripts/restore.sh` sind nicht freigegebene Prototypen. Beim Entfernen der Testinstallation Volumes nicht pauschal mit `down -v` löschen. Echte Dokumente erst nach erfolgreicher Rechte-, Backup- und Restore-Grundabnahme importieren.
