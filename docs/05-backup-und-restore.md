# Backup und Wiederherstellung

> **Version 1.0:** Nur Paperless und seine für die Wiederherstellung benötigte Konfiguration. Die [Gesamtarchitektur](00-plattformarchitektur.md#6-backuprestore) verlangt zusätzlich eine unabhängige verschlüsselte Kopie; keine vorsorglichen Moduladapter.

## Verbindliches Ziel

Die microSD-Karte des Raspberry Pi enthält das Betriebssystem. Docker-Daten, Datenbank, Import, produktives Archiv und Export liegen auf der USB-SSD. Ein zusätzliches, separates lokales Backup-Medium ist erforderlich; Typ und Kapazität vor der Grundabnahme festlegen. Keine NAS, keine Cloud-Sicherung. Eine zusätzlich räumlich getrennte, verschlüsselte und nicht dauerhaft beschreibbare Kopie ist für die dauerhafte Nutzung wichtiger Daten erforderlich. Medium und Intervalle bei Inbetriebnahme festlegen (z. B. getrennt aufbewahrtes USB-Medium). Gemeinsamer Hardwareausfall, Diebstahl und Kompromittierung bleiben mit einer lokalen Sicherung allein unzureichend abgesichert.

- Wöchentlicher Sicherungstermin; eine neue Sicherung nur bei relevanten Änderungen seit der letzten erfolgreichen Sicherung.
- Während der Erstdigitalisierung zusätzlich nach größeren Scan-Sitzungen sichern; manuell auslösbare Sicherung und Sicherung vor Änderungen am System oder Updates.
- Paperless-eigenen Document Exporter inkrementell nutzen und mit einer platzsparenden, deduplizierten, versionierten Sicherung kombinieren.
- Beide Benutzer, ihre Dokumente, Metadaten, Berechtigungen und Workflows sowie die lokale Compose-Konfiguration müssen beim vollständigen Restore wiederherstellbar sein.

## Datenträger und Vorbereitung

Das separate lokale Backup-Medium eindeutig anhand Modell, Kapazität und UUID identifizieren; vorhandene Inhalte bei Bedarf sichern. Als Daten-Datenträger mit ext4 vorbereiten (Formatierung löscht Daten; nur nach ausdrücklicher Freigabe). Weder System-microSD noch produktive SSD formatieren oder als Backup-Ziel verwenden. Über UUID unter `/mnt/paperless-backup` einhängen. Vor jeder Sicherung tatsächlichen Mountpoint, erwartete UUID, Schreibbarkeit und freien Speicherplatz prüfen. Bei fehlendem oder falschem Datenträger abbrechen, niemals ersatzweise auf System-microSD oder produktive SSD sichern. Kein Zugriff für normale Paperless-Benutzer oder Scanner.

## Sicherungsablauf

1. Wöchentlich den Sicherungslauf auslösen. Import und gleichzeitige Bearbeitungen für einen konsistenten Export abschließen bzw. pausieren. Noch nicht importierte Dateien im Verbrauchsordner verarbeiten oder separat berücksichtigen.
2. Paperless Document Exporter in einen dauerhaft vorhandenen, lokalen Arbeitsordner auf der SSD ausführen (z. B. `modules/paperless/export/current`); inkrementell aktualisieren, entfernte Dateien und Prüfsummen anhand der verwendeten Version testen. Arbeitsordner ist kein Backup.
3. Relevante Änderungen umfassen neue, geänderte und gelöschte Dokumente, Metadaten, Konten, Rechte, Workflows und lokale Konfiguration. Restic-Funktion `--skip-if-unchanged` mit stabilen Exportpfaden und eingesetzter Version prüfen. Wenn Export-Metadaten unnötige Snapshots auslösen, zuerst das tatsächliche Verhalten und vorhandene Optionen prüfen. Kein eigener semantischer Vergleich ohne belegten Bedarf; im Zweifel einen zusätzlichen sicheren Snapshot einem verlorenen Änderungsstand vorziehen.
4. Export einschließlich Manifest, Originalen, Archivdateien, Metadaten und relevanter lokaler Konfiguration in einen verschlüsselten, deduplizierten Snapshot auf dem separaten lokalen Backup-Medium übernehmen. Paperless-Version und Wiederherstellungsinformationen miterfassen, insbesondere relevante Host-Konfiguration (Mount-UUIDs, Docker-/Containerd-Pfade und Startschutz, SSH-/Netzwerk-Konfiguration) für Neuaufbau nach microSD-Ausfall; sensible Werte ausschließlich verschlüsselt sichern.
5. Unabhängige Kopie in festzulegendem Intervall aktualisieren; getrennte Aufbewahrung und Zugriff auf Wiederherstellungsschlüssel sicherstellen.
6. Erst nach erfolgreichem Snapshot und Prüfung den letzten Sicherungsstand fortschreiben. Bei Fehlern den letzten gültigen Stand erhalten, Fehler lokal protokollieren und sichtbar machen. Parallelstarts verhindern.
7. Kapazität und Integrität regelmäßig prüfen. Alte Stände erst nach erfolgreicher neuer Sicherung gemäß Aufbewahrungsregeln entfernen; keine Löschung bei fehlgeschlagenem Backup. Originale während der Erstdigitalisierung erst nach kontrolliertem Scan, verifizierter Sicherung und unabhängig wiederherstellbarer Kopie zur Entsorgung freigeben, sofern sie nicht ohnehin aufzubewahren sind.

Als bevorzugte Implementierungsoption ist [Restic](https://restic.net/) vorgesehen: deduplizierte, verschlüsselte Snapshots statt vollständiger Kopien pro Woche. Die Auswahl und Einrichtung werden im Praxistest bestätigt. Der Wiederherstellungsschlüssel darf nicht ausschließlich auf einem produktiven Datenträger liegen; er muss dem Administrator auch bei deren Ausfall verfügbar sein. Keine Zugangsdaten ins Repository.

### Aufbewahrung

Startvorschlag, abhängig vom tatsächlichen Speicherbedarf: bis zu 8 wöchentliche und 6 monatliche Sicherungsstände sowie bis zu 3 besonders gekennzeichnete Vor-Update-Sicherungen. Ein monatlicher Stand kann ein bereits vorhandener Snapshot sein; unveränderte Daten erfordern keine zusätzliche Kopie. Kapazität überwachen und Regeln im Praxistest festlegen. Bei wöchentlichem Normalbetrieb ist ein Verlust von bis zu sieben Tagen Änderungen möglich, bei einem ausgefallenen Sicherungslauf auch länger.

## Restore

| Bedarf | Verfahren |
| --- | --- |
| Versehentlich gelöschtes eigenes Dokument | Benutzerbezogene Wiederherstellung über den Paperless-Papierkorb (90 Tage) |
| Geänderte Metadaten | Änderungshistorie zur Prüfung nutzen; nötigenfalls gezielte Korrektur oder Restore |
| Endgültig gelöschtes eigenes Dokument | Administrator stellt den gewählten Snapshot in einer isolierten Testinstanz wieder her und übernimmt gezielt das betreffende Dokument mit Metadaten und korrektem Eigentümer in die Produktivinstanz |
| SSD- oder Systemausfall | Administrator baut das System neu auf, stellt den vollständigen Snapshot wieder her und importiert den Export für beide Benutzer |

Keine Rücksetzung der gemeinsamen Produktivdatenbank für die Wiederherstellung eines einzelnen Dokuments. Ein Restore darf keine neueren Dokumente oder Änderungen des anderen Kontos überschreiben. Zugriff auf Gesamt-Backups ist ausschließlich administrativ.

Für den Vollrestore eine leere Instanz mit identischer Paperless-Version und passend rekonstruierter Konfiguration verwenden; keine produktiven Volumes löschen. API-Tokens sind nicht Teil des Paperless-Exports und bei Bedarf neu anzulegen. Tailscale separat wieder installieren, den alten Knoten widerrufen, den neuen autorisieren und die lokal dokumentierten Routen und Zugriffsregeln kontrollieren; Fernzugriff und die Zuordnung der Tailscale-Identitäten zu den Paperless-Konten für beide Rollen erneut testen. Keine unkontrollierte Wiederverwendung des VPN-Geräteschlüssels. Anmeldung, Dokumentanzahl, Originaldateien, Suche, Metadaten und private sowie gezielt freigegebene Zugriffsrechte für beide Benutzer kontrollieren.

## Abnahme vor dem produktiven Einsatz

- Unveränderte Woche: kein neuer Snapshot, soweit mit vorhandenen Funktionen zuverlässig möglich; Änderungen an Dokumenten und Metadaten (einschließlich Löschung und Berechtigungen) erzeugen einen neuen Sicherungsstand.
- Inkrementeller Export aktualisiert den Bestand; früherer Snapshot bleibt wiederherstellbar. Unveränderte Nutzdaten werden nicht als vollständige Kopie erneut auf das lokale Backup-Medium geschrieben.
- Fehlendes oder falsches Backup-Medium, voller Datenträger und unterbrochener Export oder Snapshot führen zu einem kontrollierten Fehler; letzter gültiger Stand bleibt erhalten.
- Wiederherstellung eines gelöschten Dokuments pro Benutzer testen. Bei Einzelrestore bleibt der neuere Bestand des anderen Benutzers unverändert.
- Unabhängige verschlüsselte Kopie und separaten Wiederherstellungsschlüssel testen.
- Vollrestore aus einer früheren Sicherung in eine leere Testinstanz einschließlich Dokumenten, Metadaten, Benutzerkonten und Berechtigungen durchführen.

## Implementierungsstatus

Die vorhandenen Skripte `modules/paperless/scripts/backup.sh` und `modules/paperless/scripts/restore.sh` sind frühe Prototypen für vollständige Exportverzeichnisse. Sie entsprechen noch nicht dem hier vereinbarten inkrementellen Snapshot-Konzept und dürfen nicht als produktiver Sicherungsdienst geplant oder als freigegebenes Restore-Verfahren verwendet werden. Umsetzung und Test erfolgen in Issue #4.

Quellen: [Paperless Administration](https://docs.paperless-ngx.com/administration/), [Paperless Configuration](https://docs.paperless-ngx.com/configuration/), [Raspberry Pi Configuration](https://www.raspberrypi.com/documentation/computers/configuration.html), [Restic Dokumentation](https://restic.readthedocs.io/en/stable/).
