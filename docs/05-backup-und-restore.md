# Backup und Wiederherstellung

> **Version 1.0:** Vorhandenes lokales Paperless-Backup und dokumentierte Wiederherstellung. Eine unabhängige Kopie, Sicherung der allgemeinen Netzlaufwerke, ein vollständiger Host-Neuaufbau und ein gesonderter Backup-Nachweis für KI-Ergebnisse sind keine V1.0-Voraussetzungen. [Gesamtarchitektur](00-plattformarchitektur.md#6-backuprestore).

[Benutzeranleitung](anleitung-paperless-zugang.md) · [Administration](07-administration.md) · [Nachbau](02-installation.md)

## Sicherungsumfang auf einen Blick

| Was? | Tatsächlicher Umfang und Umgang |
| --- | --- |
| Gesichert | Paperless-Export mit Dokumenten, Metadaten, Konten, Eigentümern, Objektberechtigungen und Workflows; ausgewählte Host-, Compose- und Samba-Konfiguration einschließlich der lokalen Passwortseiten-Konfiguration. Der noch nicht importierte Verbrauchsordner ist kein gesicherter Paperless-Bestand. |
| Ziel | Verschlüsseltes Restic-Repository auf der Backup-Partition des zusätzlichen lokalen Laufwerks. Der Export-Arbeitsordner auf der Daten-SSD ist selbst kein unabhängiges Backup. |
| Rhythmus und Aufbewahrung | Wöchentlich und zusätzlich manuell nach größeren Scan-Sitzungen oder vor Updates. Regulär die letzten zwei sowie acht wöchentliche und sechs monatliche Stände; bis zu drei markierte Vor-Update-Stände. Ein Snapshot kann mehrere Aufbewahrungskriterien erfüllen. |
| Wiederherstellungsschlüssel | Nicht im Snapshot enthalten. Lokal root-geschützt und vom Betreiber zusätzlich unabhängig von den produktiven Datenträgern offline aufbewahrt; ohne Schlüssel kein Zugriff auf das verschlüsselte Backup. |
| Allgemeine Netzlaufwerke | Persönliche Laufwerke und Austausch sind **nicht** enthalten. Sie liegen mit dem Backup auf demselben physischen Laufwerk und teilen dessen Ausfallrisiko. |
| Temporäre KI-Ergebnisse | Nicht importierte Vorschläge im Austausch sind nicht im Paperless-Backup. Vertrauliche Dateien nach Ende des Laufs bewusst in den persönlichen Ordner verschieben; auch dieser ist nicht automatisch gesichert. Ohne eigene verfügbare Kopie können unübernommene Vorschläge verloren gehen. |

Eine unabhängige Backup-Kopie ist nicht eingerichtet und keine V1.0-Voraussetzung. Das lokale Backup schützt nicht zuverlässig gegen gemeinsamen Verlust, Diebstahl oder Kompromittierung von Server und Sicherungsmedium. Eine erfolgreiche Sicherung erfasst nur bis zu ihrem Zeitpunkt vorliegende Änderungen.

## Wiederherstellung nach Anwendungsfall

### Dokument im Papierkorb

1. Mit dem persönlichen Konto in Paperless anmelden und den **Papierkorb** öffnen.
2. Das eigene Dokument auswählen und **Wiederherstellen** wählen; anschließend in der Dokumentenliste kontrollieren. Die Frist ist auf 90 Tage eingestellt; endgültig gelöschte oder abgelaufene Dokumente sind dort nicht mehr verfügbar.
3. Ist das Dokument nicht im Papierkorb, die Administration um die nachfolgende Prüfung einer geeigneten Sicherung bitten.

**Nachweis:** Für beide Konten wurde ein eigenes synthetisches Dokument im Papierkorb wiederhergestellt und der Zugriff des jeweils anderen Kontos verwehrt. Der tatsächliche automatische Ablauf nach 90 Tagen wurde nicht abgewartet. [Testergebnis](../modules/paperless/README.md#synthetische-tests-und-offene-rechte).

### Endgültig gelöschtes Dokument aus einer Sicherung

1. Administration: Den Zeitpunkt ermitteln, zu dem das Dokument noch vorhanden war, und ein passendes älteres Snapshot auswählen. Nach dem Snapshot entstandene Dokumente oder Änderungen können darin fehlen; Snapshots und Dateilisten enthalten sensible Angaben und bleiben lokal.
2. Backup-Medium, Schlüssel und Daten-SSD-Mount prüfen. `sudo /usr/local/sbin/paperless-restore <SNAPSHOT-ID>` stellt ausschließlich in ein neu angelegtes, root-geschütztes Verzeichnis auf der Daten-SSD wieder her; `latest` ist nur geeignet, wenn der neueste Stand das Dokument noch enthält. Die eigene Snapshot-ID statt des Platzhalters einsetzen. Bei defekter Daten-SSD erst eine sichere alternative Umgebung vorbereiten; das Skript setzt den geprüften SSD-Mount voraus.
3. Den Export in einer **leeren, getrennten Paperless-Testinstanz gleicher Version** wie [unten beschrieben](#wiederherstellung-und-erneute-abnahme) importieren. Dort Original und Metadaten gezielt prüfen und das benötigte Dokument anschließend bewusst in das richtige produktive Konto übernehmen. Eigentümer, Metadaten und gegebenenfalls einzelne Objektfreigaben kontrollieren und nötigenfalls gezielt wiederherstellen.
4. Die produktive Datenbank nicht auf einen alten Stand zurücksetzen und keine produktiven Volumes überschreiben. Das isolierte Restore enthält vertrauliche Daten; nur geschützte Zugriffe erlauben und nach Abschluss sachgerecht entfernen.

**Nachweis und Grenze:** Je ein synthetisches Original beider Konten wurde aus einem Snapshot extrahiert und in eine Testinstanz importiert. Ausgewählte Metadaten und eine Testfreigabe wurden dort separat übertragen. Eine allgemeine automatische Einzelwiederherstellung aller Metadaten und Rechte oder ein produktiver Einzelrestore ist damit nicht nachgewiesen.

### Vollständiger Paperless-Restore in eine getrennte Umgebung

1. Eine **leere und isolierte** Testinstanz derselben Paperless-Version mit eigener Datenbank, eigenen Volumes und ausreichend Platz vorbereiten. Niemals produktive Volumes oder Ports wiederverwenden. Den passenden Snapshot mit dem Restore-Skript in ein neues geschütztes Verzeichnis auspacken.
2. Den gesicherten Paperless-Export gemäß der [technischen Schrittfolge](#wiederherstellung-und-erneute-abnahme) in die Testinstanz importieren. Die Host-Konfiguration nur separat prüfen; sie nicht pauschal über das laufende System entpacken.
3. Beide Konten, Eigentümer, Metadaten, Workflows, Dokumente, OCR-Suche und gezielte Freigaben kontrollieren. API-Tokens sind nicht im Paperless-Export und müssen bei Bedarf neu angelegt werden. Eine Rückkehr in den produktiven Betrieb benötigt eine eigene, bewusst geplante Entscheidung.

**Nachweis:** Ein isolierter Vollrestore mit synthetischen Dokumenten in eine leere Testinstanz wurde für die damals vorhandenen Konten, Workflows und getesteten Rechte erfolgreich durchgeführt. Später hinzugefügte Berechtigungen und die gesondert gesicherte Samba-Passwortseite waren nicht Teil dieser Vollabnahme.

### Ausfall von Systemkarte, Daten-SSD oder Server

1. Ausfall eingrenzen und keine Datenträger formatieren oder vorhandene Volumes löschen. Das Backupmedium und den unabhängig aufbewahrten Schlüssel schützen.
2. **Systemkarte:** Ist die Daten-SSD intakt, zunächst eine neue Systeminstallation vorbereiten und vorhandene SSD und Backup eindeutig identifizieren. **Daten-SSD:** Ein Ersatzmedium und eine getrennte Umgebung vorbereiten; nicht auf ein vermeintliches leeres Verzeichnis der Systemkarte ausweichen. **Server:** Ersatzgerät und Netzwerkzugang vorbereiten; beide Datenträger getrennt prüfen.
3. Die [Nachbauanleitung](02-installation.md) und die unten beschriebene gesicherte Host-Konfiguration als Orientierung verwenden. Tailscale-Zugang und Gerätefreigaben kontrolliert wiederherstellen; anschließend den geeigneten Paperless-Snapshot zunächst getrennt prüfen. Neuere Änderungen als der gewählte Snapshot fehlen.

**Nachweis und Grenze:** SSD-Abwesenheit und Wiederanlauf wurden am Referenzsystem getestet; ein vollständiger Host-Neuaufbau nach Ausfall von Karte, SSD oder Server wurde nicht durchgeführt und ist keine V1.0-Voraussetzung.

## Verbindliches Ziel

Die microSD-Karte des Raspberry Pi enthält das Betriebssystem. Docker-Daten, Datenbank, Import, produktives Archiv und Export liegen auf der USB-SSD. Ein zusätzliches lokales Backup-Medium ist eingerichtet. Eine unabhängige Kopie ist nicht eingerichtet und keine V1.0-Voraussetzung. Gemeinsamer Hardwareausfall, Diebstahl und Kompromittierung bleiben mit einer lokalen Sicherung allein unzureichend abgesichert.

- Wöchentlicher Sicherungstermin; die installierte Restic-Version kann auch bei unverändertem Bestand einen zusätzlichen deduplizierten Snapshot erzeugen.
- Während der Erstdigitalisierung zusätzlich nach größeren Scan-Sitzungen sichern; manuell auslösbare Sicherung und Sicherung vor Änderungen am System oder Updates.
- Paperless-eigenen Document Exporter inkrementell nutzen und mit einer platzsparenden, deduplizierten, versionierten Sicherung kombinieren.
- Beide Benutzer, ihre Dokumente, Metadaten, Berechtigungen und Workflows sowie die lokale Compose-Konfiguration müssen beim vollständigen Restore wiederherstellbar sein.

## Datenträger und Vorbereitung

Das separate lokale Backup-Medium eindeutig anhand Modell, Kapazität und UUID identifizieren; vorhandene Inhalte bei Bedarf sichern. Als Daten-Datenträger mit ext4 vorbereiten (Formatierung löscht Daten; nur nach ausdrücklicher Freigabe). Weder System-microSD noch produktive SSD formatieren oder als Backup-Ziel verwenden. Über UUID unter `/mnt/paperless-backup` einhängen. Vor jeder Sicherung tatsächlichen Mountpoint, erwartete UUID, Schreibbarkeit und freien Speicherplatz prüfen. Bei fehlendem oder falschem Datenträger abbrechen, niemals ersatzweise auf System-microSD oder produktive SSD sichern. Kein Zugriff für normale Paperless-Benutzer oder Scanner.

Der Betreiber hat entschieden, dass eine unabhängige zweite Sicherungskopie, die Sicherung der allgemeinen Netzlaufwerke, ein vollständiger Host-Neuaufbau und ein gesonderter Backup-Nachweis für KI-Ergebnisse keine V1.0-Voraussetzungen sind. Die lokale Sicherung schützt nicht zuverlässig gegen gemeinsamen Verlust, Diebstahl oder Kompromittierung von Server und Sicherungsdatenträger. Die allgemeinen Netzlaufwerke sind nicht gesichert. Diese Grenzen bleiben bestehen; der Betreiber hat das unabhängige V1.0-Abschlussreview durchgeführt.

## Sicherungsablauf

1. Wöchentlich den Sicherungslauf auslösen. Import und gleichzeitige Bearbeitungen für einen konsistenten Export abschließen bzw. pausieren. Noch nicht importierte Dateien im Verbrauchsordner verarbeiten oder separat berücksichtigen.
2. Paperless Document Exporter in einen dauerhaft vorhandenen, lokalen Arbeitsordner auf der SSD ausführen (z. B. `modules/paperless/export/current`); inkrementell aktualisieren, entfernte Dateien und Prüfsummen anhand der verwendeten Version testen. Arbeitsordner ist kein Backup.
3. Relevante Änderungen umfassen neue, geänderte und gelöschte Dokumente, Metadaten, Konten, Rechte, Workflows und lokale Konfiguration. Restic-Funktion `--skip-if-unchanged` mit stabilen Exportpfaden und eingesetzter Version prüfen. Wenn Export-Metadaten unnötige Snapshots auslösen, zuerst das tatsächliche Verhalten und vorhandene Optionen prüfen. Kein eigener semantischer Vergleich ohne belegten Bedarf; im Zweifel einen zusätzlichen sicheren Snapshot einem verlorenen Änderungsstand vorziehen.
4. Export einschließlich Manifest, Originalen, Archivdateien, Metadaten und relevanter lokaler Konfiguration in einen verschlüsselten, deduplizierten Snapshot auf dem separaten lokalen Backup-Medium übernehmen. Paperless-Version und Wiederherstellungsinformationen miterfassen, insbesondere relevante Host-Konfiguration (Mount-UUIDs, Docker-/Containerd-Pfade und Startschutz, SSH-/Netzwerk-Konfiguration) für Neuaufbau nach microSD-Ausfall; sensible Werte ausschließlich verschlüsselt sichern.
5. Den Wiederherstellungsschlüssel unabhängig vom produktiven Datenträger sicher aufbewahren. Eine zusätzliche unabhängige Kopie ist nicht eingerichtet und keine V1.0-Voraussetzung.
6. Erst nach erfolgreichem Snapshot und Prüfung den letzten Sicherungsstand fortschreiben. Bei Fehlern den letzten gültigen Stand erhalten, Fehler lokal protokollieren und sichtbar machen. Parallelstarts verhindern.
7. Kapazität und Integrität regelmäßig prüfen. Alte Stände erst nach erfolgreicher neuer Sicherung gemäß Aufbewahrungsregeln entfernen; keine Löschung bei fehlgeschlagenem Backup. Originale während der Erstdigitalisierung erst nach kontrolliertem Scan, verifizierter Sicherung und unabhängig wiederherstellbarer Kopie zur Entsorgung freigeben, sofern sie nicht ohnehin aufzubewahren sind.

[Restic](https://restic.net/) ist für deduplizierte, verschlüsselte Snapshots eingerichtet. Der Wiederherstellungsschlüssel darf nicht ausschließlich auf einem produktiven Datenträger liegen; er muss der Administration auch bei deren Ausfall verfügbar sein. Keine Zugangsdaten ins Repository.

### Aufbewahrung

Die eingerichteten Regeln behalten für reguläre Läufe die letzten zwei sowie acht wöchentliche und sechs monatliche Stände und bis zu drei besonders gekennzeichnete Vor-Update-Sicherungen. Ein monatlicher Stand kann ein bereits vorhandener Snapshot sein; unveränderte Nutzdaten werden dedupliziert. Kapazität überwachen. Bei wöchentlichem Normalbetrieb ist ein Verlust von bis zu sieben Tagen Änderungen möglich, bei einem ausgefallenen Sicherungslauf auch länger.

## Restore

Die Sicherung enthält auch die lokale Konfiguration der Samba-Passwortverwaltung: deren `.env`, Compose-Datei, Dockerfile, Anwendung und Vorlage liegen im verschlüsselten `host-config/config.tar`. Nach einem Restore das Archiv zuerst in ein leeres, geschütztes Prüfverzeichnis entpacken; die enthaltenen Dateien für den Passwortdienst kontrollieren und nur diese gezielt an den vorgesehenen Ort auf der Daten-SSD zurückkopieren. Die `.env` mit Modus 600 schützen. Anschließend das Image wie in der [Modulanleitung](../modules/samba-password/README.md) neu bauen, die private Serve-Route wiederherstellen und die Funktion zunächst mit temporären Konten prüfen. Keine Passwörter oder Einladungslinks in Git übernehmen. Die Aufnahme der Dateien in einen neuen Snapshot und dessen Restic-Integritätsprüfung wurden kontrolliert; ein eigener Restore dieses neu ergänzten Moduls wurde noch nicht durchgeführt.

Beispiel für die geschützte Bereitstellung des Archivs aus dem letzten Snapshot auf einem wiederhergestellten Host mit eingehängtem Sicherungsmedium und lokal verfügbarem Restic-Schlüssel:

```sh
sudo install -d -m 700 /root/paperless-restore-review
sudo sh -c 'umask 077; restic -r /mnt/paperless-backup/restic-repository --password-file /etc/paperless-backup/restic-password dump latest /host-config/config.tar > /root/paperless-restore-review/config.tar'
sudo tar -tf /root/paperless-restore-review/config.tar
sudo tar -C /root/paperless-restore-review -xf /root/paperless-restore-review/config.tar \
  srv/home-server/samba-password/.env \
  srv/home-server/samba-password/compose.yml \
  srv/home-server/samba-password/Dockerfile \
  srv/home-server/samba-password/app.py \
  srv/home-server/samba-password/templates/change.html
```

Vor dem gezielten Zurückkopieren vorhandene Dateien und Mounts kontrollieren; das Archiv niemals pauschal über das laufende System entpacken. Nach Abschluss das geschützte Prüfverzeichnis entfernen, da es unverschlüsselte Konfiguration enthält. Die Befehlsfolge für diese neu ergänzten Dateien ist dokumentiert, aber noch nicht als Wiederherstellungslauf abgenommen.

| Bedarf | Verfahren |
| --- | --- |
| Versehentlich gelöschtes eigenes Dokument | Benutzerbezogene Wiederherstellung über den Paperless-Papierkorb (90 Tage) |
| Geänderte Metadaten | Änderungshistorie zur Prüfung nutzen; nötigenfalls gezielte Korrektur oder Restore |
| Endgültig gelöschtes eigenes Dokument | Administration prüft einen geeigneten Snapshot getrennt und übernimmt das Dokument gezielt; Metadaten und Eigentümer einzeln kontrollieren |
| SSD- oder Systemausfall | Ersatz vorbereiten und vorhandenen Snapshot getrennt prüfen; vollständiger Host-Neuaufbau bisher nicht praktisch durchgeführt |

Keine Rücksetzung der gemeinsamen Produktivdatenbank für die Wiederherstellung eines einzelnen Dokuments. Ein Restore darf keine neueren Dokumente oder Änderungen des anderen Kontos überschreiben. Zugriff auf Gesamt-Backups ist ausschließlich administrativ.

Für den Vollrestore eine leere Instanz mit identischer Paperless-Version und passend rekonstruierter Konfiguration verwenden; keine produktiven Volumes löschen. API-Tokens sind nicht Teil des Paperless-Exports und bei Bedarf neu anzulegen. Nur wenn der tatsächliche Server ersetzt oder Tailscale neu eingerichtet wird, den alten Knoten gegebenenfalls widerrufen, den neuen autorisieren und die lokal dokumentierten Routen und Zugriffsregeln kontrollieren; ein isolierter Test erfordert keine Änderung am produktiven Tailnet. Keine unkontrollierte Wiederverwendung des VPN-Geräteschlüssels. Anmeldung, Dokumentanzahl, Originaldateien, Suche, Metadaten und private sowie gezielt freigegebene Zugriffsrechte für beide Benutzer kontrollieren.

## Dokumentierte und weitere Prüfungen

- Ein unveränderter Testlauf erzeugte mit der eingesetzten Restic-Version einen weiteren deduplizierten Snapshot. Der inkrementelle Export und ein früherer wiederherstellbarer Snapshot wurden geprüft.
- Fehlendes oder falsches Medium und ein kontrollierter Abbruch beim Wartungsbeginn wurden simuliert; der letzte Snapshot blieb erhalten. Ein tatsächlich voller Datenträger und ein Abbruch während `prune` wurden nicht praktisch getestet.
- Zwei synthetische Dokumente wurden einzeln extrahiert und in die Testinstanz übernommen; die allgemeine produktive Einzelwiederherstellung aller Metadaten und Rechte ist nicht nachgewiesen.
- Eine unabhängige verschlüsselte Kopie ist nicht eingerichtet und für V1.0 nicht vorausgesetzt; der Betreiber bestätigte die separate Aufbewahrung und den Abgleich des Wiederherstellungsschlüssels.
- Ein isolierter Vollrestore mit synthetischen Dokumenten, Konten, ausgewählten Rechten und Workflows wurde durchgeführt; der vollständige Host-Neuaufbau nicht.

## Implementierungsstatus

Auf dem Referenzsystem ist ein zusätzliches lokales USB-Laufwerk mit GPT und vier ext4-Partitionen eingerichtet. Die geprüfte SMART-Gesamtbewertung und ein kurzer Selbsttest waren fehlerfrei; eine Langzeit- oder Oberflächenprüfung erfolgte nicht. Alle Partitionen sind per UUID mit `nofail` eingebunden. Für die Beispiele stehen neutrale Namen; die tatsächlichen persönlichen Freigabenamen und Pfade werden ausschließlich lokal verwaltet.

| Zweck | Anteil | Größe ungefähr | Beispiel-Mountpunkt |
| --- | ---: | ---: | --- |
| Verschlüsseltes Paperless-Backup | 60 % | 558,9 GiB | `/mnt/paperless-backup` |
| Persönliches Netzlaufwerk A | 19 % | 177,0 GiB | `/srv/shares/benutzer-a` |
| Persönliches Netzlaufwerk B | 19 % | 177,0 GiB | `/srv/shares/benutzer-b` |
| Gemeinsames Austauschlaufwerk | 2 % | 18,6 GiB | `/srv/shares/austausch` |

Die drei allgemeinen Netzlaufwerke sind **nicht** Bestandteil dieses Backups. Sie liegen wie das lokale Paperless-Backup auf demselben physischen Laufwerk; ein Defekt kann alle vier Partitionen gleichzeitig betreffen. Nur das Restic-Repository ist verschlüsselt, die ext4-Netzlaufwerke selbst sind es nicht. Der Betreiber akzeptiert das gegenwärtige Risiko; eine unabhängige Kopie und deren Restore-Test sind nicht eingerichtet und keine V1.0-Voraussetzung. Die synthetische Rechte- und Backup-/Restore-Grundprüfung wurde vor dem laufenden Pilot dokumentiert.

### Netzlaufwerke und Mountschutz

| Freigabe | Konto A | Konto B | Scannerkonto |
| --- | --- | --- | --- |
| Persönlich A | Lesen, Schreiben, Ändern, Löschen | kein Zugriff | kein Zugriff |
| Persönlich B | kein Zugriff | Lesen, Schreiben, Ändern, Löschen | kein Zugriff |
| Austausch | Lesen, Schreiben, Ändern, Löschen | Lesen, Schreiben, Ändern, Löschen | kein Zugriff |

Die getrennten zugrunde liegenden Konten `files-a` und `files-b` sind Linux-Systemkonten ohne Shell; die gemeinsame Gruppe heißt `share-exchange`. Persönliche SMB-Anmeldenamen werden ausschließlich lokal über Sambas `username map` in `/etc/samba/username.map` auf diese Konten abgebildet. Die bestehenden Passwörter und Gruppen bleiben erhalten; ein gleichnamiges administratives Linux-Konto wird dafür nicht verwendet. Die internen Kontonamen bleiben technisch als SMB-Anmeldenamen möglich, da die Zuordnung zusätzliche Namen bereitstellt und keine alten Namen sperrt. Die jeweiligen Dateisystemwurzeln gehören dem passenden Konto und sind auf `0700` beschränkt; der Austauschordner gehört `root:share-exchange` und verwendet `2770`, Dateien `0660`. Samba prüft für jede Freigabe über `root preexec` und [check-share-mount](../core/host/check-share-mount) den exakten Mountpunkt, die erwartete UUID und ext4; bei Fehler wird die Verbindung abgelehnt. Die zwei vorhandenen Scannerfreigaben bleiben getrennt. Das Backup-Dateisystem und das Paperless-Archiv werden nicht über SMB freigegeben. In den drei Netzlaufwerken ist `lost+found` mittels `hide files` ausgeblendet; der Systemordner und seine Berechtigungen bleiben unverändert.

Die lokalen Mountverzeichnisse darunter gehören root, sind leer und mit Modus `000` sowie dem ext4-Attribut `+i` geschützt. Dadurch kann auch ein root-Prozess bei fehlendem Mount nicht versehentlich Dateien auf der Systemkarte anlegen. Fehlende und falsche Share-Mounts sowie Schreibversuche auf die verdeckten Verzeichnisse wurden in privaten Mount-Namespaces geprüft. Vor Wartung an einem **ausgehängten** Mountverzeichnis muss dessen Unveränderlichkeitsattribut gezielt mit `chattr -i` entfernt und anschließend wieder gesetzt werden; niemals `chattr` unbesehen auf den eingehängten Datenverzeichnissen ausführen. Die Freigaben verwenden weiterhin nur den eingerichteten lokalen IPv4-Listener; DHCP-Adressänderungen erfordern eine Anpassung der Samba-Bindung und Scannerziele.

Für einen Neuaufbau vor dem Formatieren das ausdrücklich freigegebene Zielgerät anhand von Modell, eindeutiger Gerätekennung, Kapazität und Mountstatus prüfen; niemals eine wechselnde Gerätenummer allein verwenden. Vier an 1 MiB ausgerichtete GPT-Partitionen mit Grenzen bei ungefähr 60 %, 79 %, 98 % und dem nutzbaren Ende anlegen und einzeln ext4 formatieren. Die leeren Mountverzeichnisse **vor** dem Einhängen root-eigen mit Modus `000` und `chattr +i` vorbereiten. In `/etc/fstab` jede echte Dateisystem-UUID einzeln mit `ext4 defaults,nofail,nodev,nosuid,x-systemd.device-timeout=5s 0 2` eintragen. Platzhalter im Beispiel niemals ungeprüft auf ein bestehendes System anwenden:

```text
UUID=<BACKUP-UUID> /mnt/paperless-backup ext4 defaults,nofail,nodev,nosuid,x-systemd.device-timeout=5s 0 2
UUID=<A-UUID> /srv/shares/benutzer-a ext4 defaults,nofail,nodev,nosuid,x-systemd.device-timeout=5s 0 2
UUID=<B-UUID> /srv/shares/benutzer-b ext4 defaults,nofail,nodev,nosuid,x-systemd.device-timeout=5s 0 2
UUID=<AUSTAUSCH-UUID> /srv/shares/austausch ext4 defaults,nofail,nodev,nosuid,x-systemd.device-timeout=5s 0 2
```

Die root-geschützte lokale Datei `/etc/paperless-backup/mounts.conf` enthält die tatsächlichen Werte `BACKUP_UUID`, `SHARE_A_UUID`, `SHARE_B_UUID`, `SHARE_COMMON_UUID` und die passenden Pfade `SHARE_A_PATH`, `SHARE_B_PATH`, `SHARE_COMMON_PATH`. Namen und Werte stammen von den überprüften lokalen Mounts. Anschließend den Prüfhelfer installieren und in den drei persönlichen Samba-Freigaben jeweils `root preexec = /usr/local/libexec/check-share-mount a`, `b` beziehungsweise `exchange` und `root preexec close = yes` setzen. `valid users` auf das jeweilige Konto beziehungsweise `@share-exchange` beschränken, Gastzugriff untersagen und den Scanner-Freigabeblock unverändert lassen. Die lokale Namenszuordnung hat die Form `files-a = <SMB-ANMELDENAME-A>` und `files-b = <SMB-ANMELDENAME-B>`; die globale Samba-Option lautet `username map = /etc/samba/username.map`. In den drei allgemeinen Freigaben blendet `hide files = /lost+found/` den Systemordner aus. Für Austausch `force group = share-exchange`, `create mask = 0660`, `force create mode = 0660`, `directory mask = 2770` und `force directory mode = 2770` setzen. Vor Neustart `testparm` und danach die gesamte Zugriffsmatrix erneut testen.

Auf einem Windows-Gerät mit dem persönlichen SMB-Konto den Explorer öffnen und in der Adressleiste `\\<SERVER-IP>\<PERSOENLICHE-FREIGABE>` beziehungsweise `\\<SERVER-IP>\<AUSTAUSCH-FREIGABE>` eingeben. Über „Dieser PC → Netzlaufwerk verbinden“ kann jeweils ein Laufwerksbuchstabe gewählt werden. „Verbindung mit anderen Anmeldeinformationen herstellen“ auswählen und den lokal zugeordneten persönlichen SMB-Anmeldenamen mit dem bestehenden Passwort eingeben; Passwörter nicht in Befehle oder Dokumentation schreiben. Die tatsächlichen Freigabenamen stehen lokal in der Samba-Konfiguration. Windows erlaubt innerhalb einer Sitzung unter Umständen keine gleichzeitigen Verbindungen zu demselben Server mit unterschiedlichen Konten; bestehende Verbindungen dann zuvor trennen.

Mit synthetischen Dateien wurden Lesen, Schreiben, Umbenennen und Löschen in den persönlichen Freigaben und der Austausch beider Konten getestet. Zusätzlich wurde für beide persönlichen Freigaben eine neu erzeugte Datei über SMB überschrieben, zurückgelesen und gelöscht; die geänderten Inhalte wurden verglichen. Gegenseitiger Zugriff und Scannerzugriff auf alle drei neuen Freigaben wurden abgewiesen. Der Betreiber bestätigte die Windows-Explorer-Abnahme für Anlegen, Ändern und Löschen vor der Umstellung der Anmeldenamen. Die neuen Namen wurden danach über SMB mit bestehenden Passwörtern und den unprivilegierten Eigentümern getestet; ein erneuter Explorer-Test mit den neuen Namen steht noch aus. Die Ausblendung wurde für alle drei Freigaben in der Samba-Konfiguration und für eine Freigabe anhand des gesetzten Hidden-Attributs geprüft. Wer die Anzeige versteckter Dateien aktiviert, kann den Namen weiterhin sehen; die unveränderten Dateisystemrechte schützen den Ordner. Fehlendes beziehungsweise falsches Medium wurde isoliert simuliert; ein physischer Ausfall des zusätzlichen Laufwerks ist noch offen.

Eine erste Vorprüfung des zusätzlichen Tests wurde abgebrochen, weil `smbclient allinfo` auch bei einer fehlenden Datei den Exitstatus 0 lieferte. Dessen Bereinigung versuchte, zwei feste synthetische Testdateinamen zu löschen; die Administration bestätigte, dass sie keine Dateien mit diesen Namen angelegt oder kopiert hatte. Der korrigierte Test verwendete zufällige, vorher auf Nichtvorhandensein geprüfte Namen und verglich die Dateiinhalte direkt; seine temporären Dateien und Zugangsdaten wurden entfernt.

### Lokales Backup und Betrieb

Das installierte [Backup-Skript](../modules/paperless/scripts/backup.sh) prüft vor dem Export und vor Restic-Schritten den Daten-SSD-Mount, die Backup-UUID, ext4, einen Schreibtest und mindestens 5 GiB freien Platz. `flock` verhindert parallele Läufe. Es stoppt Paperless-Webdienst, Consumer und Scheduler, beendet den Worker geordnet, prüft leeren Importordner und Aufgabenwarteschlange und führt den inkrementellen Document Exporter mit `--compare-checksums --compare-json --delete` aus. Ein während des Exports eintreffender Scan bricht den Lauf vor einem neuen Snapshot ab; danach werden die Dienste wieder gestartet. Die 5-GiB-Grenze garantiert keinen ausreichenden Platz für beliebig große Änderungen; Restic-Fehler müssen überwacht werden.

Restic sichert den Export und ausgewählte lokale Hostkonfiguration verschlüsselt. Dazu gehören Compose und lokale Umgebungsdatei, Mount- und Samba-Konfiguration, Dienst- und Mountschutz sowie mit `tdbbackup` gesicherte Samba-Kontodaten. Temporäre Konfigurationsdateien auf der SSD sind nur root zugänglich; sensible Inhalte gehören niemals ins Repository. Der Restic-Schlüssel ist nicht im Snapshot enthalten. Der Betreiber hat eine unabhängige Offline-Kopie bestätigt und mit der root-geschützten lokalen Schlüsseldatei verglichen; ein vollständiger Neuaufbau ausschließlich mit der Offline-Kopie steht noch aus.

Der Timer `paperless-backup.timer` ist wöchentlich aktiv; der installierte systemd-Dienst wurde manuell erfolgreich gestartet. Während des Exports ist Paperless vorübergehend nicht verfügbar. Manuell nach Scan-Sitzungen beziehungsweise vor Updates:

```bash
sudo /usr/local/sbin/paperless-backup routine
sudo /usr/local/sbin/paperless-backup pre-update
sudo systemctl status paperless-backup.timer paperless-backup.service
sudo journalctl -u paperless-backup.service -n 100 --no-pager
sudo /usr/local/sbin/home-server-check
```

Zur erneuten Installation nach Prüfung der lokalen Konfiguration `restic`, `tdb-tools` und `acl` installieren, ein root-eigenes Verzeichnis `/etc/paperless-backup` mit Modus `0700` und darin den zuvor unabhängig gesicherten Schlüssel als Datei `restic-password` mit Modus `0600` bereitstellen. Auf dem UUID-geprüften, root-eigenen Backup-Mount das leere Repository mit `restic init` und dieser Passwortdatei initialisieren. Das darf ein bereits vorhandenes Repository nicht überschreiben. Aus einer geprüften Projektkopie die Skripte und Units installieren:

```bash
sudo install -m 755 core/host/check-share-mount /usr/local/libexec/check-share-mount
sudo install -m 755 modules/paperless/scripts/backup.sh /usr/local/sbin/paperless-backup
sudo install -m 755 modules/paperless/scripts/restore.sh /usr/local/sbin/paperless-restore
sudo install -m 644 modules/paperless/scripts/paperless-backup.service modules/paperless/scripts/paperless-backup.timer /etc/systemd/system/
sudo install -m 755 core/monitoring/home-server-check /usr/local/sbin/home-server-check
sudo systemctl daemon-reload
sudo systemctl enable --now paperless-backup.timer
```

Das aktuelle Skript setzt den Compose-Projektnamen `paperless-home` sowie die Container `paperless-home-webserver-1` und `paperless-home-broker-1` voraus. Bei einer abweichenden Installation müssen diese Namen vor Inbetriebnahme kontrolliert und bewusst angepasst werden. Eine vollständige Wiederherstellung der Host- und Samba-Konfiguration einschließlich Kontospeicher wurde noch nicht praktisch nachgestellt.

Reguläre Snapshots behalten die letzten zwei sowie acht wöchentliche und sechs monatliche Stände; gesondert gekennzeichnete Vor-Update-Snapshots werden auf drei begrenzt. Ein isolierter Test mit vier Vor-Update-Ständen bestätigte die Begrenzung auf drei. Auf dem Referenzsystem enthält das reguläre Bookworm-Paket Restic 0.14.0 `--skip-if-unchanged` nicht. Ein Test ohne absichtliche Änderung erzeugte deshalb einen zusätzlichen Snapshot, übernahm aber nur wenig zusätzliche deduplizierte Daten. Bei einer Version mit dieser Option versucht das Skript sie für reguläre Läufe zu verwenden; ob Export- und Dateimetadaten dann tatsächlich unverändert bleiben, ist zu prüfen.

Der letzte erfolgreiche Status wird erst nach Snapshot, Aufbewahrungspflege, `prune` und einer abschließenden `restic check`-Prüfung fortgeschrieben. Nach der damaligen Bereinigung der synthetischen Testdokumente wurde ein reguläres Backup mit `PAPERLESS_BACKUP_KEEP_HISTORY=1` erstellt: Die Snapshot-Aufbewahrungspflege wurde einmalig ausgelassen, `prune` und die abschließende Prüfung liefen, und beide zuvor vorhandenen Snapshots blieben erhalten. Dieser historische Snapshot enthielt damals null Dokumente und den Posteingangstag; daraus folgt keine Aussage über spätere Snapshots. Historische Snapshots enthalten frühere synthetische Dokumente und unterliegen der regulären Aufbewahrung. Beim lesenden Abgleich am 30.12.2026 lag der letzte erfolgreiche Stand vom 27.12.2026 vor; danach vorgenommene Änderungen waren darin noch nicht enthalten. Der aktuelle Stand muss im Betrieb über Timer beziehungsweise manuellen Sicherungslauf kontrolliert werden. Die lokale Überwachung prüft Medium, freien Platz, Fehlerstatus und ein Sicherungsalter von höchstens acht Tagen; sie versendet keine Benachrichtigung. Fehlendes und falsches Medium, ein kontrollierter Abbruch während des Wartungsbeginns, eine während des Exports eintreffende Datei und ein veralteter Zeitstempel wurden simuliert. Der letzte Snapshot blieb erhalten, Paperless startete wieder. Ein tatsächlich voller Datenträger und ein Abbruch während `restic prune` sind noch nicht praktisch geprüft.

### Wiederherstellung und erneute Abnahme

Das [Restore-Skript](../modules/paperless/scripts/restore.sh) entpackt einen gewählten Snapshot ausschließlich in ein neu angelegtes Unterverzeichnis `restore-tests` auf der verifizierten SSD; es überschreibt keine produktive Datenbank. Als root aufrufen: `sudo /usr/local/sbin/paperless-restore latest` oder eine konkrete Snapshot-ID. Das ausgegebene Verzeichnis enthält `current` mit dem Paperless-Export und `host-config` mit vertraulicher Konfiguration. Die Dateien bleiben lokal und sind wie Zugangsdaten zu schützen.

Für einen Vollrestore in eine Testinstanz die [isolierte Compose-Vorlage](../modules/paperless/restore-test/compose.yml) in ein **neues leeres** Arbeitsverzeichnis auf der SSD kopieren. Dort getrennte leere Verzeichnisse `pg`, `broker`, `data`, `media`, `consume` und `export` anlegen; PostgreSQL muss `pg` durchqueren können, die Paperless-Verzeichnisse müssen der für die Testinstanz gewählten UID/GID gehören. Den Inhalt von `current` ausschließlich in das neue Test-`export` kopieren. In einer root-geschützten lokalen `.env` frische Testwerte `RESTORE_DB_PASSWORD` und `RESTORE_SECRET_KEY` erzeugen; keine Produktions-Volumes oder Zugangsdaten verwenden. Die Vorlage veröffentlicht keinen Port und verwendet ein internes Docker-Netz. Mit einem eigenen Compose-Projektnamen starten, Datenbankmigrationen abwarten, die vier Paperless-Dienste der **Testinstanz** stoppen und `document_importer --no-progress-bar /usr/src/paperless/export` im Test-Webcontainer ausführen. Anschließend die Testdienste starten und Eigentümer, Benutzer, Berechtigungen, Workflows und Suche prüfen. Nach dem Test nur die eindeutig identifizierten Testcontainer und Testdateien entfernen.

Beispiel für einen erneuten Test: `RESTOREDIR` auf das vom Restore-Skript ausgegebene neue Verzeichnis und `TEMPLATE` auf die Compose-Vorlage einer geprüften Projektkopie setzen. `RESTORE_UID` und `RESTORE_GID` auf eigene, nicht privilegierte numerische Kennungen setzen; diese werden sowohl in der Testumgebung als auch für die Testverzeichnisse verwendet. Die Kennungen und Pfade vor Ausführung prüfen. Die Befehle erzeugen frische Testpasswörter ausschließlich im neuen root-geschützten Arbeitsverzeichnis. Diese angepasste Befehlsfolge wurde nicht erneut vollständig ausgeführt:

```bash
set -eu
sudo /usr/local/libexec/check-home-server-mount
case "$RESTOREDIR" in /srv/home-server/paperless/export/restore-tests/restore-*) ;; *) exit 1 ;; esac
[ "$(sudo realpath -e "$RESTOREDIR")" = "$RESTOREDIR" ]
[ -z "$(sudo docker ps -aq --filter label=com.docker.compose.project=issue4restore)" ]
[ -z "$(sudo docker network ls -q --filter label=com.docker.compose.project=issue4restore)" ]
WORK="$RESTOREDIR/isolated-test"
sudo test ! -e "$WORK"
sudo install -d -m 700 "$WORK" "$WORK/pg" "$WORK/broker" "$WORK/data" "$WORK/media" "$WORK/consume" "$WORK/export"
sudo chmod 755 "$WORK/pg"
sudo cp -- "$TEMPLATE" "$WORK/compose.yml"
sudo cp -a -- "$RESTOREDIR/current/." "$WORK/export/"
sudo chown -R "$RESTORE_UID:$RESTORE_GID" "$WORK/data" "$WORK/media" "$WORK/consume" "$WORK/export"
sudo sh -c 'umask 077; printf "RESTORE_DB_PASSWORD=%s\nRESTORE_SECRET_KEY=%s\nRESTORE_UID=%s\nRESTORE_GID=%s\n" "$(openssl rand -hex 24)" "$(openssl rand -hex 32)" "$2" "$3" > "$1/.env"' sh "$WORK" "$RESTORE_UID" "$RESTORE_GID"
sudo docker compose --env-file "$WORK/.env" -p issue4restore -f "$WORK/compose.yml" up -d
```

Nach erfolgreichem Start und Migrationen das Ziel nochmals als **leere Testinstanz** prüfen. Nur die Testcontainer mit dem eigenen Projektnamen verwenden:

```bash
sudo docker exec --user paperless issue4restore-web-1 python manage.py shell -c 'from documents.models import Document; print(Document.objects.count())'
# Nur bei Ausgabe 0 fortfahren.
sudo docker exec issue4restore-web-1 s6-svc -d /run/service/svc-consumer /run/service/svc-webserver /run/service/svc-scheduler /run/service/svc-worker
sudo docker exec issue4restore-web-1 s6-svwait -d -a -t 120000 /run/service/svc-consumer /run/service/svc-webserver /run/service/svc-scheduler /run/service/svc-worker
sudo docker exec --user paperless issue4restore-web-1 document_importer --no-progress-bar /usr/src/paperless/export
sudo docker exec issue4restore-web-1 s6-svc -u /run/service/svc-consumer /run/service/svc-webserver /run/service/svc-scheduler /run/service/svc-worker
```

Schlägt ein Schritt fehl, die Testdienste mit dem letzten Befehl wieder starten und den Fehler untersuchen. Nach der Prüfung `sudo docker compose --env-file "$WORK/.env" -p issue4restore -f "$WORK/compose.yml" down` ausführen. Das root-geschützte Testverzeichnis enthält sensible Konfiguration und darf nach eindeutiger Prüfung seiner Identität entfernt werden. Diese Anleitung verändert keine Produktions-Volumes; sie ersetzt nicht den noch offenen vollständigen Host-Neuaufbau.

Der Vollrestore wurde mit Paperless 3.6.2 in einer leeren, netzisolierten Testinstanz praktisch durchgeführt: zwölf synthetische Dokumente, beide regulären Konten samt unveränderten Passwort-Hashes, Eigentümer, vier aktive Workflows, ein Test-Tag und eine gezielte Objektfreigabe waren vorhanden; OCR-Suche und Zugriffstrennung funktionierten. Zwei Originale wurden zusätzlich einzeln aus dem Snapshot extrahiert, auf Inhalt und Eigentümer geprüft und jeweils in die Testinstanz importiert. Ausgewählte Metadaten und die Testfreigabe wurden dort separat übertragen; eine allgemeine automatisierte Einzelwiederherstellung sämtlicher Metadaten und Rechte ist damit nicht nachgewiesen. Der produktive Bestand wurde dabei nicht überschrieben; Testfreigabe und Test-Tag wurden anschließend entfernt.

Quellen: [Paperless Administration](https://docs.paperless-ngx.com/administration/), [Paperless Configuration](https://docs.paperless-ngx.com/configuration/), [Raspberry Pi Configuration](https://www.raspberrypi.com/documentation/computers/configuration.html), [Restic Dokumentation](https://restic.readthedocs.io/en/stable/).
