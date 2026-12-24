# Scanner: Epson WorkForce DS-790WN

> **Einordnung:** Dieses Dokument beschreibt das Paperless-Fachmodul. Das übergeordnete Zielkonzept und die verbindlichen Anmelde- und Sicherheitsanforderungen stehen in der [Gesamtarchitektur](00-plattformarchitektur.md).

**Status:** Der Scanner war bei der Einrichtung noch nicht betriebsbereit. Die zwei Paperless-Importordner und Zuordnungsregeln sind für synthetische Tests vorbereitet; Samba und die Scannerprofile sind noch nicht eingerichtet oder abgenommen. Die folgenden Samba- und Geräteangaben sind ein Entwurf, keine freigegebene Anleitung für echte Dokumente.

## Samba auf dem Pi

Einen eigenen lokalen Linux-Benutzer `scanner` ohne Shell und Homeverzeichnis anlegen. Er bekommt ausschließlich Zugriff auf den Importordner. Den bestehenden Importordner im Projektverzeichnis auf der Daten-SSD verwenden. Die übergeordneten Verzeichnisse müssen für das Betreiberkonto zugänglich sein. SMB-Import nur bei verifiziertem SSD-Mount freigeben; fehlende SSD darf keine Dateien auf der Systemkarte erzeugen. Samba verwendet hier absichtlich das Betreiberkonto für Dateizugriffe innerhalb der Freigabe.

```bash
sudo useradd --system --no-create-home --shell /usr/sbin/nologin scanner
sudo smbpasswd -a scanner
```

Im Verzeichnis `modules/paperless` mit `realpath consume` den absoluten Pfad bestimmen. Folgende Freigabe an /etc/samba/smb.conf anhängen; Pfad und Linux-Kontoname ersetzen:

```ini
[paperless-scan]
    path = /srv/home-server/paperless/consume
    valid users = scanner
    force user = BETREIBER
    read only = no
    guest ok = no
    create mask = 0600
    directory mask = 0700
    browseable = no
```

Die zwei Profile sind eine Auswahlhilfe, keine Identitätsprüfung. Falsche Profilwahl und liegen gebliebene Importdateien mit Testdaten prüfen. Scanner-SMB nicht für den allgemeinen Fernzugriff freigeben. Kein SMB1 aktivieren. Vor Freigabe des Scanners mit `sudo testparm` und `sudo systemctl restart smbd` prüfen. Unter Windows die beiden Unterordner per SMB mit dem Scanner-Konto testen. Den Import erst nach Einrichtung der Workflows produktiv nutzen.

Die Beispiel-Freigabe allein genügt nicht: Samba muss auf die tatsächlich benötigte lokale Schnittstelle und Zugriffsmöglichkeit begrenzt werden; Tailscale darf sie nicht freigeben. `smbd` benötigt eine systemd-Abhängigkeit vom SSD-Mount sowie dieselbe UUID-Prüfung wie Docker. Ohne gültigen Mount darf kein Start und kein Schreibzugriff auf die Systemkarte möglich sein. Die Rechte der übergeordneten Verzeichnisse und des für Dateizugriffe vorgesehenen Kontos müssen vorab geprüft werden: Das aktuelle Projektverzeichnis ist root-eigen und nicht für andere Konten durchquerbar. Keine Rechte oder Freigabe unbesehen lockern. Fehlende/deaktivierte Paperless-Regeln müssen vor Freigabe des Scanners erkannt und behandelt werden; eine deaktivierte Auffangregel kann sonst eigentümerlose Dokumente erzeugen.

Bei der erneuten Bestandsaufnahme waren SSD, Docker und Paperless verfügbar; Samba war nicht installiert. Der vorhandene Docker-Schutz verwendet `RequiresMountsFor`, `BindsTo` und eine UUID-Prüfung vor dem Start. Die beiden Profilordner liegen hinter einem nur für root durchquerbaren Projektverzeichnis; ein bloßes `force user` auf das vorhandene Betreiberkonto würde deshalb nicht ausreichen. Dateizugriff und Mountschutz müssen vor der Freigabe gezielt eingerichtet und getestet werden. Die Absicherung der Auffangregel muss einen tatsächlich fehlenden oder deaktivierten Workflow erkennen und behandeln; eine bloß tägliche Kontrolle kann eine zwischenzeitliche Offenlegung nicht verhindern.

## Epson

Zwei Favoriten am Touchscreen einrichten:

- Benutzer A: `\\home-server\paperless-scan\benutzer-a`
- Benutzer B: `\\home-server\paperless-scan\benutzer-b`

Falls Namensauflösung nicht funktioniert, die stabile lokale IP statt home-server verwenden. Benutzer scanner und das Samba-Kennwort hinterlegen.

Startprofil: PDF, Duplex, 300 dpi, Farbe oder automatische Farbauswahl, Leerseiten überspringen, Doppeleinzugserkennung aktiv. Mehrseitige zusammengehörende Dokumente als eine Datei scannen; getrennte Dokumente separat erfassen. OCR übernimmt Paperless. Test: je ein mehrseitiges PDF in beide Ziele scannen und Eigentümer sowie Volltext prüfen.

Quelle zur Modellbezeichnung und Netzwerkfunktion: [Epson DS-790WN](https://www.epson.eu/en_EU/products/scanners/document-scanner/workforce-ds-790wn/p/32136). Die konkrete Einrichtung mit diesem Modell ist noch nicht praktisch geprüft.
