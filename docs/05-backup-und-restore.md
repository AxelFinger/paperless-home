# Backup und Wiederherstellung

Die vereinbarte Sicherung ist ein USB-Stick am Raspberry Pi. Er ist ein zweiter Datenträger, keine unabhängige Sicherung gegen einen gemeinsamen Ausfall. Keine zusätzliche NAS oder Cloud erforderlich.

## Vorbereitung

USB-Stick nach Prüfung der Gerätebezeichnung mit einem geeigneten Linux-Dateisystem (ext4 empfohlen) einrichten. Achtung: Formatieren löscht vorhandene Daten. Über UUID dauerhaft unter /mnt/paperless-backup einhängen; mit `findmnt --mountpoint /mnt/paperless-backup` prüfen. Dem Betreiberkonto Schreibrechte auf dem Datenträger geben. Kein produktiver Import während einer Sicherung, weil Export und gleichzeitige Änderungen keinen konsistenten Zeitpunkt garantieren.

```bash
bash scripts/backup.sh /mnt/paperless-backup
```

Das Skript exportiert alle Dokumente und Metadaten in einen temporären Ordner auf der SSD, kopiert sie mit .env und Compose-Konfiguration in einen datierten Ordner auf dem USB-Stick und markiert diesen erst nach erfolgreicher Kopie als fertig. Kein automatisches Löschen älterer Sicherungen: Kapazität kontrollieren und nur nach geprüftem neuem Backup alte Sicherungen bewusst entfernen. `.env` enthält Geheimnisse; Stick nicht frei im Netz freigeben. Noch nicht importierte Dateien im Eingangsordner sind nicht Teil des Exports und müssen vor dem Backup verarbeitet sein.

Nach dem ersten erfolgreichen Test kann der Befehl über einen täglichen Cronjob mit Protokollierung geplant werden (z. B. 02:00 Uhr, absoluter Skriptpfad; Benutzer benötigt Docker-Zugriff). Fehlermeldungen regelmäßig prüfen.

## Wiederherstellung

Nur in einer frischen, leeren Instanz durchführen, zunächst als Test auf einem separaten System. Die in der Sicherung hinterlegte Paperless-Version und Konfiguration verwenden; Import zwischen unterschiedlichen Versionen vermeiden. Die Datei .env lokal mit Modus 600 ablegen und IP anpassen. Docker-Volumes der Produktivinstanz nicht löschen.

```bash
docker compose up -d
# Auf vollständigen Start warten.
bash scripts/restore.sh /mnt/paperless-backup/ZEITSTEMPEL
```

Kontoanmeldung, Dokumentzahl, Stichproben, OCR-Suche und Berechtigungen kontrollieren. API-Tokens müssen gegebenenfalls neu erstellt werden. Ein erfolgreiches Kopieren ersetzt keinen Wiederherstellungstest.

Quelle: [Administration / Backup](https://docs.paperless-ngx.com/administration/).
