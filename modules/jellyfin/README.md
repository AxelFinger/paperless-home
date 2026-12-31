# Jellyfin: gemeinsame Musik

Jellyfin läuft als eigenes Compose-Modul. Die gemeinsame Musik liegt auf der
Daten-SSD unter `/srv/home-server/music`. Windows verwendet den bestehenden
Pfad `Austausch/Musik`; Nextcloud bindet dort dieselben Dateien über eine
zusätzliche SMB-Freigabe ein. Jellyfin liest denselben Ordner schreibgeschützt.
Es gibt keine zweite Musikablage oder Synchronisationssoftware.

## Voraussetzungen und Installation

Vorausgesetzt sind die verifizierte Daten-SSD mit Docker-Mountschutz, der
eingehängte Austausch, dessen bestehende Samba-Gruppe und Nextcloud mit
External Storage. Die Beispiele enthalten keine individuellen Zugangsdaten.
Die SSD-UUID und beide Mounts vor jeder Einrichtung kontrollieren; bei
fehlendem oder falschem Medium abbrechen. Keine bestehenden Ordner ersetzen.

1. `/srv/home-server/music` auf der eingehängten SSD mit der bestehenden
   Austauschgruppe und Modus `2770` anlegen. Unter dem eingehängten Austausch
   `/srv/shares/austausch/Musik` als root-eigenes Verzeichnis mit Modus `000`
   anlegen: Ohne den Bind-Mount dürfen Benutzer dort nicht auf das darunter
   liegende Dateisystem schreiben.
2. Die Datei [srv-shares-austausch-Musik.mount](srv-shares-austausch-Musik.mount)
   nach `/etc/systemd/system/` kopieren. Sie bindet den SSD-Ordner ein und
   hängt von beiden Mounts ab. Mit `systemctl daemon-reload` und
   `systemctl enable --now srv-shares-austausch-Musik.mount` aktivieren. Mit
   `mountpoint -q /srv/shares/austausch/Musik` und `findmnt` kontrollieren.
   Der vorhandene SSD-UUID-Schutz von Docker und Samba bleibt erforderlich.
3. Für Nextcloud zusätzlich eine nicht auflistbare SMB-Freigabe `MusicSSD` auf
   `/srv/home-server/music` einrichten: nur die bestehende Austauschgruppe
   zulassen, als Gruppe erzwingen und Schreiben erlauben. Datei- und
   Verzeichnismasken wie beim Austausch setzen. Als `root preexec` die
   vorhandene SSD-UUID-Prüfung mit `root preexec close = yes` verwenden.
   Gastzugang und SMB1 bleiben deaktiviert. Konfiguration mit `testparm -s`
   prüfen und Samba kontrolliert neu laden; vorhandene Freigaben erhalten.
4. In Nextcloud für jedes der beiden Konten einen administrativen SMB-Mount
   `/Austausch/Musik` auf `MusicSSD` anlegen und jeweils nur dem betreffenden
   Konto zuordnen. Authentifizierung: **Vom Benutzer eingegeben, in der
   Datenbank speichern**; Änderungserkennung bei direktem Zugriff aktivieren,
   Weiterfreigabe deaktivieren. Die Benutzer geben unter **Dateien → Externer
   Speicher → Musik** ihre vorhandenen Netzlaufwerk-Zugangsdaten selbst ein.
5. Unter `/srv/home-server/jellyfin` getrennte Verzeichnisse `config`, `cache`
   und `install` anlegen. `config` und `cache` dem in der lokalen `.env`
   gewählten unprivilegierten Benutzer und der Austauschgruppe zuordnen.
   [Compose](compose.yaml), [.env.example](.env.example) und
   [network.xml.example](network.xml.example) nach `install` kopieren. Die
   `.env` lokal aus der Vorlage erstellen und die numerische Gruppen-ID
   eintragen; Datei nur für root lesbar machen. Die Netzwerkvorlage unter
   `config/config/network.xml` ablegen und `LOKALE-SERVER-IP` lokal durch die
   eigene LAN-Adresse ersetzen. Jellyfin bindet an Loopback und diese LAN-IP.
6. Im Installationsverzeichnis `docker compose config -q` und `docker compose
   up -d` ausführen. Docker und der Musikordner dürfen nur auf der verifizierten
   SSD liegen. Jellyfin verwendet Host-Netzwerk für DLNA, mit LAN-Zugriff auf
   Port 8096; es darf keine Router-Portweiterleitung eingerichtet werden.
7. Mit `tailscale serve --bg --https=8443 http://127.0.0.1:8096` eine private
   HTTPS-Route zusätzlich zu den vorhandenen Routen einrichten. Die bestehenden
   Tailnet-Grants gezielt um TCP 8443 für die beiden berechtigten Konten und
   den Server erweitern. Adresse: `https://<EIGENER-TAILSCALE-NAME>:8443/`.
   Keine Base-URL setzen, da diese das DLNA-Plugin beeinträchtigen kann.
8. Die Ersteinrichtung über HTTPS abschließen, zwei persönliche Konten anlegen
   und eine Musikbibliothek mit `/music` erstellen. Dem zweiten Konto Zugriff
   auf die Bibliothek geben. Internet-Metadatenanbieter sind in der Referenz
   deaktiviert und können bei Bedarf in Jellyfin eingestellt werden. Das
   offizielle DLNA-Plugin aus dem Jellyfin-Katalog installieren und Jellyfin
   anschließend neu starten. In der Referenz laufen Jellyfin 12.4 und
   DLNA-Plugin 14. Bei älteren Kombinationen kann die DLNA-Albumansicht trotz
   indexierter Musik leer bleiben; kompatible Versionen im Katalog prüfen.
9. Den Pioneer per Netzwerkkabel mit demselben Heimnetz verbinden. Unter
   **Home → Network/Bluetooth → Wi-Fi → Off (Wired)** die Kabelverbindung
   wählen und DHCP aktiviert lassen. Unter **NET → Music Server** den
   angezeigten Server und anschließend **Musik → Alben** wählen; Erkennung
   und Wiedergabe prüfen. Bei „No Server“ zuerst
   kontrollieren, ob der Receiver tatsächlich die Kabelverbindung verwendet.

Status: `docker compose ps`; stoppen: `docker compose stop`; starten:
`docker compose up -d`. Updates kontrolliert vorbereiten, Image-Version in
[compose.yaml](compose.yaml) ändern und `docker compose pull` sowie
`docker compose up -d` ausführen; Plugin-Kompatibilität beachten.
Vor einem Versionssprung Jellyfin stoppen und `config` einschließlich Datenbank
und die bisherige Compose-Datei als geschützte Rückfallkopie sichern und prüfen.
Ein Downgrade nach Datenbankmigration erfordert die vollständige Rücksicherung
dieser Kopie; spätere Jellyfin-Änderungen gehen dabei verloren. Der Wechsel der
Referenzinstallation von 10.11.10 auf 12.4 wurde mit einer verglichenen lokalen
Rückfallkopie durchgeführt; eine Rücksicherung wurde nicht durchgeführt.

## Nutzung und Grenzen

Über Tailscale die private HTTPS-Adresse im Browser oder in der Jellyfin-App
öffnen und mit dem persönlichen Jellyfin-Konto anmelden. Musik über Windows
oder Nextcloud nach **Austausch → Musik** kopieren; mobile Uploads erfolgen in
der Nextcloud-App bei aktivem Tailscale. Auf dem Pioneer unter **NET → Music
Server** Jellyfin wählen und die gemeinsame Bibliothek öffnen. DLNA arbeitet
im lokalen Netz und bietet nicht dieselbe persönliche Anmeldung wie Jellyfin.
Kompatible Formate möglichst direkt abspielen; Transkodierung ist kein Ziel.

Der Austausch selbst liegt auf einer kleinen separaten Partition. SMB meldete
für dessen verschachtelten Musikordner zunächst die kleinere freie Kapazität,
obwohl die Dateien auf der SSD liegen. Die zusätzliche Freigabe `MusicSSD`
meldete dagegen den freien SSD-Platz. Für Nextcloud wird sie unter
`Austausch/Musik` eingebunden; Nextcloud lieferte bei der Prüfung für SMB
keine verlässliche freie Kapazität. Auf Windows kann für große Kopiervorgänge
bei Bedarf dieselbe Freigabe `MusicSSD` direkt verbunden werden. Es sind keine
separaten Dateien. Konkrete große Nextcloud-Uploads sind nicht nachgewiesen;
PHP meldete 512 MiB und Apache 1 GiB pro Anfrage. Nextcloud-Clients können
stückweise hochladen; die tatsächlich nutzbare Gesamtgröße hängt auch vom
Client und von Zeitlimits ab.

## Prüfstand

Die verifizierte SSD hatte bei Einrichtung rund 855 GiB frei. Bind-Mount,
SSD-Ziel und ein synthetischer Upload über Nextcloud wurden geprüft; die
separate SSD-Freigabe meldete per SMB die SSD-Kapazität. Jellyfin 12.4,
die private HTTPS-Route und das offizielle DLNA-Plugin wurden gestartet.
Ein synthetisches Audiosignal wurde in der Bibliothek gefunden, im
Laptop-Browser abgespielt und nach dem Test entfernt. Der Betreiber bestätigte
die Sichtbarkeit im Windows-Laufwerk und einen synthetischen mobilen Upload
über Nextcloud. Die selbst hochgeladene Testdatei entfernt er später.

Jellyfin antwortete auf eine gezielte DLNA-Suchanfrage vom Laptop. Über WLAN
fand der Pioneer den Server nicht. Nach Umstellung des Receivers auf
kabelgebundenes LAN bestätigte der Betreiber die Servererkennung und die
Wiedergabe. Das Kabel bleibt angeschlossen; die Ursache der fehlenden
WLAN-Erkennung wurde nicht abschließend geklärt. Die DLNA-Bibliotheksansicht
war mit dem vorherigen DLNA-Plugin fehlerhaft: Trotz indexierter Titel lieferte
die Albumansicht keine Einträge; am Receiver traten Zugriffs- und Ladefehler
auf. Nach dem Wechsel auf Jellyfin 12.4 mit dem offiziellen DLNA-Plugin 14
lieferte die standardisierte DLNA-Abfrage die erwartete Anzahl an Alben und
Titeln. Der Betreiber bestätigte anschließend, dass die Alben am Receiver
sichtbar sind und die Wiedergabe funktioniert.
Das zweite Konto hat in Jellyfin Zugriff auf die Bibliothek,
seine persönliche Anmeldung am zusätzlichen Nextcloud-Musik-Mount und deren
Praxistest stehen laut Betreiber noch aus. Ein Upload oberhalb des freien
Platzes der Austauschpartition wurde nicht durchgeführt.

Die Musikdaten und Jellyfin-Konfiguration sind nicht im bestehenden
Paperless-Backup enthalten; an diesem wurde nichts geändert.
