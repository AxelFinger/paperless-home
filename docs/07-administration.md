# Administration im laufenden Betrieb

Diese Anleitung richtet sich an die für den Server zuständige Person mit lokalem administrativem SSH-Zugang. Persönliche Nutzer bedienen Paperless, Scanner und ihre Laufwerke anhand der [Benutzeranleitung](anleitung-paperless-zugang.md); sie benötigen keine Server- oder Benutzeradministration. Der lokale SSH-Notfallzugang bleibt unabhängig von Tailscale erhalten. Ausgabe von Journal, Konfiguration, Mount- und Netzwerkprüfungen kann vertrauliche Angaben enthalten und bleibt lokal.

## Status prüfen

Auf dem Server anmelden und die eingerichteten Dienste sowie die Datenträger kontrollieren:

```sh
systemctl is-active ssh tailscaled docker containerd smbd
systemctl --failed
findmnt -M / -o SOURCE,FSTYPE,TARGET
findmnt -M /srv/home-server -o FSTYPE,TARGET
findmnt -M /mnt/paperless-backup -o FSTYPE,TARGET
df -h / /srv/home-server /mnt/paperless-backup
sudo /usr/local/libexec/check-home-server-mount
sudo docker compose --project-directory /srv/home-server/paperless ps
systemctl status home-server-check.timer home-server-check.service --no-pager
sudo journalctl -u home-server-check.service -n 50 --no-pager
```

Erwartet werden aktive dauerhafte Dienste, die richtigen eingebundenen Datenträger, ausreichender freier Platz und gesunde Paperless-Container. Ein zeitweise beendeter `oneshot`-Prüfdienst kann `inactive (dead)` anzeigen; entscheidend sind Ergebnis und Journal, nicht ein dauerhaft laufender Prozess. `findmnt` allein beweist nicht die richtige UUID: Der Mountschutz prüft die Daten-SSD, das Backupskript zusätzlich die UUID des Sicherungsmediums. Bei `df` auf fehlende Mounts achten, da sonst das darunterliegende Dateisystem angezeigt wird. Der tägliche lokale Check prüft auch Backupalter und Fehler, versendet aber keine Nachricht. Details und bisherige Prüfungen: [Überwachung](../core/monitoring/README.md).

## Backup auslösen und prüfen

Vor größeren Änderungen, vor Updates und nach größeren Scan-Sitzungen einen passenden Wartungszeitpunkt vereinbaren. Scannen und Bearbeitung beenden und laufende Importe abwarten. Der Export macht Paperless vorübergehend nicht verfügbar. Das Skript bricht bei unzulässigen Mounts, fehlendem Platz, Importdateien oder wartenden Aufgaben ab und schützt gegen parallele Läufe.

```sh
sudo /usr/local/sbin/paperless-backup routine
sudo systemctl status paperless-backup.timer paperless-backup.service --no-pager
sudo cat /var/lib/paperless-backup/last-success
sudo journalctl -u home-server-check.service -n 50 --no-pager
```

Für ein Update statt `routine` den Aufruf `sudo /usr/local/sbin/paperless-backup pre-update` verwenden. **Erfolg:** Der gerade gestartete Befehl meldet Erfolg, beendet sich ohne Fehler und `last-success` zeigt den neuen Zeitpunkt. Der systemd-Service-Status beziehungsweise sein Journal beschreibt nur Läufe über diesen Service; ein direkt gestartetes Skript erscheint dort nicht zwingend. Für einen früheren Timerlauf zusätzlich `sudo journalctl -u paperless-backup.service -n 100 --no-pager` prüfen. Ein älterer Erfolg allein beweist keinen erfolgreichen neuen Lauf. Bei Fehler Ursache lokal beheben, gegebenenfalls Dienste kontrollieren und erneut sichern; alte Snapshots nicht vorsorglich löschen. Umfang, Aufbewahrung und [Wiederherstellung](05-backup-und-restore.md) beachten.

## Updates kontrolliert durchführen

1. Wartungszeitpunkt ankündigen, laufende Importe abschließen und ein **erfolgreiches** `pre-update`-Backup wie oben erstellen. Fehlermeldungen vor Updates beheben.
2. Versions- und Änderungshinweise für Raspberry Pi OS, Docker, Paperless und seine Abhängigkeiten prüfen. Aktuelle Compose-Datei, eingesetzte Images und lokale Konfiguration ermitteln; Versionen und individuelle Werte bleiben lokal. Bei PostgreSQL-Hauptversionswechsel eine gesonderte Migration planen. Keine unüberlegte Rückstufung einer bereits migrierten Datenbank.
3. Für Systempakete zunächst `sudo apt update` und `apt list --upgradable` ausführen; die angebotenen Änderungen prüfen. Danach bei passendem Wartungsfenster `sudo apt upgrade` interaktiv durchführen. Wenn ein Neustart erforderlich ist, geordnet neu starten und danach erneut anmelden.
4. Für ein ausdrücklich geprüftes Containerupdate die lokale Compose-Konfiguration ändern, falls die gewünschte Version dort festgelegt ist. Danach `sudo docker compose --project-directory /srv/home-server/paperless pull` und bei Erfolg `sudo docker compose --project-directory /srv/home-server/paperless up -d` ausführen. Die PostgreSQL- und Valkey-Tags im Beispiel sind nur auf Hauptversionen festgelegt; auch ein Pull ohne Änderung der Compose-Datei kann Unterversionen ändern.
5. Dienste, Mountschutz, Containerzustand, private HTTPS-Anmeldung und die letzte Sicherung kontrollieren. Bei Fehlern Änderung stoppen und anhand von Journal und [Wiederherstellung](05-backup-und-restore.md) entscheiden; keine produktiven Volumes löschen und keinen alten Export über die laufende Datenbank importieren.

Dies ist eine Betriebsanleitung; ein vollständiger Neuaufbau und jede zukünftige Updatekombination wurden nicht erprobt. Hinweise für den [Nachbau](02-installation.md) und die lokalen Modul-READMEs ergänzen sie.

## Konten, Rechte und Dokumentfreigaben

Das separate technische Administrationskonto verwaltet Benutzer, Gruppen, Workflows und explizite Objektfreigaben in Paperless. Normale Konten verwalten ihre eigenen Dokumente und Metadaten. Für gemeinsame Objekte nur die benötigten Leserechte gezielt vergeben; keine globale Dokumentfreigabe einrichten. Benutzer-, Gruppen- und Aufgabenleserechte haben die in der [Berechtigungsmatrix](04-dokumentenverwaltung.md#persönliche-metadaten-und-berechtigungen) beschriebenen Auswirkungen. Vor einer Änderung die tatsächlichen Eigentümer, Klassenrechte und Objektfreigaben prüfen; Passwörter anderer Personen nicht erfragen.

Für Tailscale Identitäten, administrative Gerätefreigabe und restriktive Grants in der eigenen Konsole kontrollieren. Bei einem verlorenen Gerät den Zugang dort gezielt entziehen. Keine Zugangsdaten, Policy-Auszüge oder Gerätekennungen veröffentlichen. Das lokale SSH-Notfallkonto nicht unbeabsichtigt aussperren.

## Scanner und Netzlaufwerke

- Ein Scan fehlt: Nutzer nach Profil und Zeitpunkt fragen, Aufgabenanzeige und Importordner nur lokal prüfen. SSD-Mount, `smbd` und die zwei Profil- sowie zwei administrativen Auffangregeln prüfen. Die Scannerauswahl ist keine Authentifizierung; fallen beide Auffangregeln aus und greift keine Profilregel, kann ein Import eigentümerlos sein. Keine Regel pauschal deaktivieren. [Scanner und Import](03-scanner.md).
- Ein Netzlaufwerk fehlt: Netzwerkverbindung und lokalen Servernamen beziehungsweise die Adresse kontrollieren; `sudo /usr/local/libexec/check-share-mount a`, `b` oder `exchange` prüft das jeweilige Medium. Danach `systemctl status smbd --no-pager` und bei Bedarf lokal `sudo testparm -s` prüfen. Die Referenz bindet Samba an eine lokale IPv4-Adresse; eine DHCP-Änderung kann die Bindung und Scannerziele ungültig machen. Keine freigegebenen Pfade auf die Systemkarte umleiten.
- Wenn das Zusatzlaufwerk fehlt, keine Schreibversuche in verdeckte Mountverzeichnisse erzwingen. Es enthält Backup und allgemeine Netzlaufwerke; Paperless und Scanner sollen weiterhin unabhängig davon funktionieren. Das Backup ist bis zur Behebung nicht aktuell.

## Häufige Störungen

| Symptom | Erste Prüfung und Vorgehen |
| --- | --- |
| HTTPS nicht erreichbar | Tailscale-Verbindung und berechtigtes Gerät prüfen, lokal `systemctl is-active tailscaled` und `sudo tailscale serve status`; Paperless-Container und Datenmount prüfen. Keine Funnel-Freigabe aktivieren. |
| Daten-SSD fehlt oder Docker startet nicht | Mountschutz und Verbindung prüfen, kontrolliert herunterfahren, falls Arbeiten an Hardware nötig sind. Nicht formatieren, Schutz nicht umgehen. [Ausfallorientierung](05-backup-und-restore.md#ausfall-von-systemkarte-daten-ssd-oder-server). |
| Backup veraltet oder fehlgeschlagen | Timer, Journal und letzten erfolgreichen Zeitpunkt prüfen; Backupmedium, UUID, freien Platz und Importwarteschlange kontrollieren. Ein alter Snapshot bleibt der letzte bekannte Stand. |
| Dokument versehentlich gelöscht | Zuerst persönlichen Papierkorb prüfen; andernfalls gezielt aus einer geeigneten Sicherung in eine getrennte Umgebung wiederherstellen. [Wiederherstellungsfälle](05-backup-und-restore.md#wiederherstellung-nach-anwendungsfall). |
| Passwortseite erreichbar, Änderung unklar | Betroffene Person prüft selbst altes und neues Passwort. Passwörter nicht erfragen oder protokollieren; Dienst und private Route anhand der [Modulanleitung](../modules/samba-password/README.md) kontrollieren. |

Einzelne Prüfbefehle wurden für dieses Dokument nicht erneut gegen das produktive System ausgeführt. Bereits dokumentierte praktische Tests stehen bei den jeweiligen Komponenten.
