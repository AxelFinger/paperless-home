# Scanner: Epson WorkForce DS-790WN

> **Einordnung:** Dieses Dokument beschreibt das Paperless-Fachmodul. Das übergeordnete Zielkonzept und die verbindlichen Anmelde- und Sicherheitsanforderungen stehen in der [Gesamtarchitektur](00-plattformarchitektur.md).

## Samba auf dem Pi

Einen eigenen lokalen Linux-Benutzer `scanner` ohne Shell und Homeverzeichnis anlegen. Er bekommt ausschließlich Zugriff auf den Importordner. Den bestehenden Importordner im Projektverzeichnis auf der Daten-SSD verwenden. Die übergeordneten Verzeichnisse müssen für das Betreiberkonto zugänglich sein. SMB-Import nur bei verifiziertem SSD-Mount freigeben; fehlende SSD darf keine Dateien auf der Systemkarte erzeugen. Samba verwendet hier absichtlich das Betreiberkonto für Dateizugriffe innerhalb der Freigabe.

```bash
sudo useradd --system --no-create-home --shell /usr/sbin/nologin scanner
sudo smbpasswd -a scanner
```

Im Verzeichnis `modules/paperless` mit `realpath consume` den absoluten Pfad bestimmen. Folgende Freigabe an /etc/samba/smb.conf anhängen; Pfad und Linux-Kontoname ersetzen:

```ini
[paperless-scan]
    path = /srv/home-server/paperless-home/modules/paperless/consume
    valid users = scanner
    force user = BETREIBER
    read only = no
    guest ok = no
    create mask = 0600
    directory mask = 0700
    browseable = no
```

Die zwei Profile sind eine Auswahlhilfe, keine Identitätsprüfung. Falsche Profilwahl und liegen gebliebene Importdateien mit Testdaten prüfen. Scanner-SMB nicht für den allgemeinen Fernzugriff freigeben. Kein SMB1 aktivieren. Vor Freigabe des Scanners mit `sudo testparm` und `sudo systemctl restart smbd` prüfen. Unter Windows die beiden Unterordner per SMB mit dem Scanner-Konto testen. Den Import erst nach Einrichtung der Workflows produktiv nutzen.

## Epson

Zwei Favoriten am Touchscreen einrichten:

- Benutzer A: `\\home-server\paperless-scan\benutzer-a`
- Benutzer B: `\\home-server\paperless-scan\benutzer-b`

Falls Namensauflösung nicht funktioniert, die stabile lokale IP statt home-server verwenden. Benutzer scanner und das Samba-Kennwort hinterlegen.

Startprofil: PDF, Duplex, 300 dpi, Farbe oder automatische Farbauswahl, Leerseiten überspringen, Doppeleinzugserkennung aktiv. Mehrseitige zusammengehörende Dokumente als eine Datei scannen; getrennte Dokumente separat erfassen. OCR übernimmt Paperless. Test: je ein mehrseitiges PDF in beide Ziele scannen und Eigentümer sowie Volltext prüfen.

Quelle zur Modellbezeichnung und Netzwerkfunktion: [Epson DS-790WN](https://www.epson.eu/en_EU/products/scanners/document-scanner/workforce-ds-790wn/p/32136). Die konkrete Einrichtung mit diesem Modell ist noch nicht praktisch geprüft.
