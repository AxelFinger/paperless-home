# Nextcloud

Eigenständiges Compose-Modul für Dateien, Kalender, Kontakte und Aufgaben. Die
persönlichen Dateien und der Austausch bleiben auf den bestehenden
Samba-Freigaben; Paperless ist ein unabhängiges Modul. Keine öffentliche
Freigabe. Die [Bedienungsanleitung](BENUTZUNG.md) beschreibt Browser und Android.

## Voraussetzungen

Ein Raspberry Pi mit funktionierendem Docker Compose, per UUID geprüft
eingehängter Daten-SSD, Samba und Tailscale Serve; zwei persönliche Samba-Konten
mit Zugriff auf die jeweiligen Freigaben. Der vorhandene Mountschutz für Docker
muss aktiv sein. Die Nextcloud-Dateien und die getrennte PostgreSQL-Datenbank
liegen auf der Daten-SSD, nicht auf den Nutzlaufwerken oder der Systemkarte.
Der Redis-Container dient Cache und Dateisperren; Cron führt Hintergrundjobs aus.
Die App hört ausschließlich auf einem lokalen Port und wird unter `/cloud/`
über das bestehende private HTTPS bereitgestellt. Für die tatsächlich genutzte
Adresse den eigenen Tailscale-Gerätenamen mit `/cloud/` ergänzen.

## Installation und Betrieb

Vor Arbeiten die SSD mit `findmnt -T /srv/home-server` und `mountpoint -q
/srv/home-server` prüfen; die tatsächliche UUID mit der lokalen Sollkonfiguration
vergleichen. Bei fehlendem oder falschem Mount abbrechen. Die folgenden Werte
werden ausschließlich lokal eingerichtet; die Datei `.env` niemals einchecken.

1. Nach Prüfung des Mounts die Moduldateien auf die SSD kopieren:

   ```sh
   sudo install -d -m 700 /srv/home-server/nextcloud/install
   sudo install -d /srv/home-server/nextcloud/app /srv/home-server/nextcloud/db
   sudo cp modules/nextcloud/{compose.yaml,Dockerfile,.dockerignore,.env.example} /srv/home-server/nextcloud/install/
   cd /srv/home-server/nextcloud/install
   sudo cp .env.example .env
   sudo chmod 600 .env
   sudo nano .env
   ```

2. In der nur für root lesbaren `.env` alle Platzhalter ersetzen. Die folgende
   Übersicht benennt Variablen, keine produktiven Werte:

   | Variable | Eigener Wert |
   |---|---|
   | `NEXTCLOUD_ROOT` | absoluter SSD-Pfad des Nextcloud-Moduls |
   | `NEXTCLOUD_PORT` | freier lokaler TCP-Port |
   | `TAILNET_HOST` | eigener Tailscale-DNS-Name ohne Schema oder Pfad |
   | `ADMIN_USER`, `ADMIN_PASSWORD` | separates Nextcloud-Administratorkonto und starkes Kennwort |
   | `DB_PASSWORD` | eigenständiges starkes Datenbankkennwort |
   | `NETWORK_SUBNET`, `NETWORK_GATEWAY` | konfliktfreies dediziertes Docker-Subnetz und sein Gateway |
   | `APP_IP`, `CRON_IP` | zwei unterschiedliche freie Adressen in diesem Subnetz |

   Vorher Docker-Netze (`docker network ls`, dann `docker network inspect
   <NETZNAME>`) und lokale Routen (`ip -4 route`) auf Überschneidungen prüfen.
   Feste App- und Cron-Adressen außerhalb des
   automatisch genutzten Anfangsbereichs wählen. Keine produktiven Passwörter
   in Befehlsausgaben, Repository oder Chat übernehmen. Für die folgenden
   Compose-Befehle als root arbeiten, damit die geschützte `.env` lesbar ist.
3. Im Installationsverzeichnis `docker compose config -q`, `docker compose build`
   und `docker compose up -d` ausführen. Docker und das Modul dürfen ohne die
   verifizierte SSD nicht starten. Den Hintergrundmodus mit `docker compose
   exec -u www-data app php occ background:cron` aktivieren.
4. Den lokalen Port mit `sudo tailscale serve --bg --set-path=/cloud/ http://127.0.0.1:<LOKALER_PORT>`
   zusätzlich zu den vorhandenen Routen eintragen. Platzhalter vorher ersetzen;
   vorhandene Serve-Routen und den Zugriff auf Paperless erhalten. HTTPS und
   native Nextcloud-Anmeldung prüfen. Funnel nicht aktivieren.
5. Für SMB die vorhandene lokale Samba-Zugriffsregel ausschließlich um die
   festen Adressen des App- und Cron-Containers ergänzen. Bestehende Interfaces,
   Scanner- und LAN-Regeln beibehalten; keine pauschale Netzfreigabe. Nach
   `testparm -s` die Konfiguration kontrolliert neu laden. Den lokalen
   Samba-Host und die Freigabenamen aus der eigenen Konfiguration ermitteln.
6. External Storage Support sowie Calendar, Contacts und Tasks in Nextcloud
   aktivieren. Die Administration legt für jedes Konto zwei SMB-Mounts an:
   das eigene Laufwerk und Austausch. Unter **Verfügbar für** jeweils nur das
   betreffende Konto auswählen. Als Authentifizierung **Vom Benutzer
   eingegeben, in der Datenbank speichern** wählen. Das persönliche
   SMB-Kennwort gibt jede Person bei der ersten Verwendung selbst ein; es wird
   nicht ins Repository übernommen. Nicht allgemein das eigenständige Anlegen
   beliebiger externer Speicher freigeben. Die Änderungserkennung unter den
   erweiterten Mount-Optionen auf Prüfung bei jedem Zugriff setzen. Pro Konto
   den fremden Zugriff ausdrücklich prüfen.
7. Persönliche Kalender und Adressbücher verwenden; einen Kalender mit
   Aufgabenliste und ein Adressbuch ausdrücklich mit Schreibrecht für das
   jeweils andere Konto teilen. Persönliche und gemeinsame Aufgaben verwenden
   die entsprechenden Kalender. Die Freigaben als zweites Konto prüfen.

## Stand der Referenzinstallation

Nextcloud 34.0.5 wurde auf der Daten-SSD eingerichtet. Die PHP-SMB-Erweiterung
(PECL-Paket 1.2.0dev, vom Paketdienst als stabil gekennzeichnet),
External Storage Support (1.26.0), Calendar (6.7.2), Contacts (8.10.2), Tasks
(0.18.1), Redis und der Cron-Hintergrundmodus sind vorhanden. Das Backend bindet
an Loopback; der private HTTPS-Aufruf erreicht die Nextcloud-Anmeldeseite. Die
bestehenden Serve-Routen blieben bei der Ergänzung erhalten. Der Container kann
den Samba-Listener erreichen. Beim ersten persönlichen Konto wurden eigenes
Laufwerk und Austausch mit lokal eingegebenen SMB-Zugangsdaten verbunden. Eine
synthetische Datei wurde über Nextcloud erstellt, über das Windows-Laufwerk
geändert, in Nextcloud gelesen und anschließend entfernt. Das zweite Konto
konnte nicht auf das persönliche Laufwerk des ersten Kontos zugreifen. Im
gemeinsamen Adressbuch sowie im gemeinsamen Kalender mit Aufgabenliste konnte
das zweite Konto synthetische Einträge anlegen und wieder entfernen. Der
Betreiber bestätigt, dass die Einrichtung und Laufwerksprüfung des zweiten
Kontos, die umgekehrte Zugriffstrennung sowie die Geräteprüfungen erledigt
sind; einzelne Prüfergebnisse wurden nicht gesondert berichtet. Er bestätigt
auch, dass die temporäre Administratorkennwortdatei gelöscht wurde.

Status: `docker compose ps`; stoppen: `docker compose stop`; starten:
`docker compose up -d`. Updates kontrolliert vorbereiten, Versionen im
Dockerfile beziehungsweise Compose ändern und `docker compose build` gefolgt von
`docker compose up -d` ausführen. Vorher Kompatibilität der Apps prüfen.
Die lokal eingerichtete Konfiguration nicht durch Beispielwerte überschreiben.

## Dateiverhalten und Grenzen

Samba bleibt maßgebliche Datenquelle. Änderungen über Windows werden nach der
konfigurierten Aktualisierung des jeweils geöffneten Ordners sichtbar; kein
permanenter Vollscan. Dieselbe Datei nicht gleichzeitig über SMB und Nextcloud
bearbeiten. Direkte SMB-Änderungen umgehen den Nextcloud-Papierkorb und dessen
Versionierung. Es gibt keine zusätzliche Synchronisierung oder übergreifende
Dateisperre. Die Smartphone-, Foto-Upload- und CalDAV/CardDAV-Prüfungen wurden
laut Betreiber erledigt; ein eigener Gerätenachweis liegt nicht vor.

Das bestehende Paperless-Backup enthält die Nextcloud-Datenbank und die
Nextcloud-Konfiguration nicht; es wurde für dieses Modul nicht verändert.
