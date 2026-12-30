# Scanner: Epson WorkForce ES-590W (J382B)

Das [Benutzerhandbuch](https://download4.epson.biz/sec_pubs/es-590w/useg/de/) beschreibt Web Config, Netzwerkordner und Voreinstellungen. Die WLAN-Verbindung bleibt unverändert. Epson Connect zeigte auf dem Referenzgerät „Nicht registriert“; dies belegt keine allgemeine Sperre ausgehender Internetverbindungen.

**Stand:** Samba und ein separates technisches Konto wurden eingerichtet; zwei auf die Profilordner beschränkte Freigaben sind aktiv. Der automatische Start von `smbd` ist mit SSD-Schutz aktiviert; andere Samba-Dienste bleiben maskiert. Beide Geräteprofile und Ziele sind mit synthetischen Scans geprüft. Ein direkt auf USB gescanntes Test-PDF wurde am Computer geöffnet; ein Test bei physisch getrenntem Netzwerk fand nicht statt. Der Betreiber bestätigt die Nutzung im laufenden Betrieb. Scanner- und Alltagstests laufen weiter und blockieren V1.0 nicht; der Betreiber hat das unabhängige V1.0-Abschlussreview durchgeführt.

## Samba und SSD-Schutz

Voraussetzungen sind das eingerichtete Paperless-System, die beiden bestehenden Importordner auf der UUID-geprüften SSD und die [Paperless-Workflows](04-dokumentenverwaltung.md). Auf einem frischen System ohne vorhandene Samba-Installation die Dienste während der Paketinstallation maskieren:

```bash
sudo systemctl mask --runtime smbd.service nmbd.service samba-ad-dc.service
sudo apt-get install -y --no-install-recommends samba smbclient acl
sudo systemctl disable nmbd.service samba-ad-dc.service
sudo systemctl mask nmbd.service samba-ad-dc.service
```

Der Linux-Benutzer `scanner` hat keine Shell und kein Homeverzeichnis; sein Samba-Kennwort wird ausschließlich lokal gesetzt und geschützt aufbewahrt. Beispiel für eine Neuinstallation, nicht für ein bereits vorhandenes Konto:

```bash
sudo useradd --system --no-create-home --shell /usr/sbin/nologin scanner
sudo smbpasswd -a scanner
```

Das Paket kann bei der Installation Dienste aktivieren. Vor Freigabe müssen `smbd`, `nmbd` und `samba-ad-dc` deaktiviert und die Konfiguration geprüft werden. `nmbd` und `samba-ad-dc` werden hier nicht benötigt. Der Zugriff erfolgt über zwei getrennte Freigaben auf die bereits vorhandenen Unterordner; das gemeinsame Importwurzelverzeichnis ist nicht freigegeben. Beide Freigaben verwenden dasselbe technische Konto. Die Auswahl des Profils ist keine Authentifizierung der Person.

Beispiel für `/etc/samba/smb.conf`: Platzhalter durch die aktuell gültige **lokale IPv4-Adresse**, das lokale IPv4-Netz und den Eigentümer der bestehenden Importordner ersetzen. Die Adresse nicht durch einen Schnittstellennamen ersetzen: Auf dem Referenzsystem würde Samba sonst auch IPv6-Adressen binden. Bei DHCP-Adressänderung muss die Bindung angepasst und geprüft werden; eine dauerhafte LAN-Adresse ist derzeit nicht nachgewiesen.

```ini
[global]
    server role = standalone server
    server min protocol = SMB2_02
    interfaces = 127.0.0.1 LOKALE_SERVER_IPV4
    bind interfaces only = yes
    smb ports = 445
    disable netbios = yes
    map to guest = Never
    hosts allow = 127.0.0.1 LOKALES_IPV4_NETZ
    hosts deny = 0.0.0.0/0 ::/0
    load printers = no
    printing = bsd
    printcap name = /dev/null

[paperless-a]
    path = /srv/home-server/paperless/consume/benutzer-a
    valid users = scanner
    force user = IMPORT_EIGENTUEMER
    read only = no
    guest ok = no
    create mask = 0600
    directory mask = 0700
    browseable = no
    follow symlinks = no

[paperless-b]
    path = /srv/home-server/paperless/consume/benutzer-b
    valid users = scanner
    force user = IMPORT_EIGENTUEMER
    read only = no
    guest ok = no
    create mask = 0600
    directory mask = 0700
    browseable = no
    follow symlinks = no
```

Das root-eigene Projektverzeichnis ist nicht allgemein durchquerbar. Auf dem Referenzsystem erhielt ausschließlich der Eigentümer des Importordners per ACL das notwendige Durchquerungsrecht, ohne andere Projektdateien freizugeben:

```bash
owner=$(sudo stat -c %U /srv/home-server/paperless/consume)
sudo setfacl -m "u:$owner:--x" /srv/home-server/paperless
```

Das Verzeichnis `/etc/systemd/system/smbd.service.d` mit `sudo mkdir -p` anlegen und darin die Datei `ssd.conf` für denselben Mountschutz wie Docker erstellen:

```ini
[Unit]
RequiresMountsFor=/srv/home-server
BindsTo=srv-home\x2dserver.mount
After=srv-home\x2dserver.mount
[Service]
ExecStartPre=/usr/local/libexec/check-home-server-mount
```

Nach Prüfung der Konfiguration `smbd` zum synthetischen Test starten; dabei bleiben `nmbd` und `samba-ad-dc` deaktiviert:

```bash
sudo systemctl daemon-reload
sudo testparm -s
sudo systemctl unmask --runtime smbd.service
sudo systemctl start smbd.service
systemctl list-dependencies smbd.service
sudo ss -lntp
```

Nach erfolgreichem Test ermöglicht `sudo systemctl enable smbd.service` den Start beim Booten. Authentifizierten Zugang, Gastablehnung und SMB1-Ablehnung sowie die IPv4-Bindung praktisch testen. Auf dem Referenzsystem waren beide Freigaben mit dem Scannerkonto erreichbar; Gastzugriff und die alte gemeinsame Freigabe wurden abgewiesen. Ein SMB1-Verbindungsversuch scheiterte bei der Protokollaushandlung. Die IPv6- und Tailscale-Schnittstellen hatten keine SMB-Listener. Die UUID-Prüfung und Mountabhängigkeit sind konfiguriert; ein erneuter physischer Ausfalltest wurde für Samba nicht durchgeführt.

Die zwei getrennten administrativen Auffangregeln und die Profilregeln sind in [Dokumente und Benutzer](04-dokumentenverwaltung.md) beschrieben. Beim Ausfall jeweils einer Auffangregel und beim simulierten Löschen der ersten blieb eine unerwartete Testdatei in einer zurückgerollten Simulation administrativ zugeordnet; fallen beide gleichzeitig aus und greift keine Profilregel, kann ein Dokument eigentümerlos werden. Diese verbleibende Grenze ist im Betrieb zu berücksichtigen.

## Scanner einrichten und testen

Web Config ist über die lokale Scanneradresse erreichbar; ein selbstsigniertes Zertifikat kann eine Warnung auslösen. Adresse am Gerät abgleichen. Als Administrator anmelden; beim unveränderten Auslieferungszustand ist der Benutzername leer und das Kennwort steht auf dem Geräteetikett. Zugangsdaten nicht dokumentieren. Unter **Scan → Kontakte** die beiden SMB-Ziele hinterlegen; die Scanner-Voreinstellungen verwenden jeweils eines dieser Ziele. Auf dem Referenzgerät sind beide Profile auf mehrseitiges PDF, 300 dpi, Farb-/Graustufenerkennung, automatische Papierformatwahl, Duplex, leere Seiten überspringen und Ultraschall-Doppeleinzugserkennung eingestellt. Schnellversand ist aktiviert, die Symbole sind blau beziehungsweise grün. OCR übernimmt Paperless. Zwei synthetische Scans wurden über SMB übertragen, korrekt zugeordnet und per OCR-Suche gefunden; das jeweils andere Konto erhielt bei Detail und Download HTTP 404 beziehungsweise 403.

Das Epson-Handbuch beschreibt unter **Einstellungen → Startbild bearbeiten** das Hinzufügen, Entfernen und Verschieben von Symbolen. Der Anwender hat die beiden Profile an erster Stelle angeordnet und weitere Symbole entfernt; sichtbar bleiben die beiden Profile, Speichergerät, Scannerwartung und Einstellungen. Ausblenden einer Funktion ist keine Deaktivierung und keine Netzwerksperre. WLAN bleibt unangetastet. Wi-Fi Direct und WSD waren deaktiviert, Netzwerk-Push-Scannen zum Computer wurde deaktiviert. Epson Connect ist nicht registriert; die Kontakte enthalten zwei SMB-Ziele, und der E-Mail-Server ist nicht eingerichtet. Die Geräteoberfläche bietet IPsec/IP-Filterung, diese ist deaktiviert; ob sie ausgehenden Internetverkehr zuverlässig begrenzt, wurde nicht nachgewiesen. Es besteht daher keine nachgewiesene allgemeine Internetsperre.

## USB-Notfallbetrieb

Einen USB-Stick direkt am Scanner anschließen, auf dem Bedienfeld **Speichergerät** auswählen und ein synthetisches Dokument als PDF scannen. Der Anwender hat das Test-PDF auf dem Stick am Computer geöffnet. Bei diesem Test waren Server und Netzwerk weiterhin verfügbar; ein echter Ausfall wurde nicht simuliert. Die Datei später bewusst mit dem gewünschten Paperless-Konto über die native Weboberfläche hochladen und Eigentümer sowie OCR kontrollieren.
