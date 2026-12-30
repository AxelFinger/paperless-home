# Host – Raspberry Pi OS

**Status:** Headless-Boot von microSD, SSD-Datenmount und Neustart mit und ohne SSD sowie ein zehnminütiger kombinierter Lasttest wurden geprüft. Ein vollständiger Host-Neuaufbau ist nicht durchgeführt und keine V1.0-Voraussetzung.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Raspberry Pi

Zielhardware: Raspberry Pi 5 mit 8 GB RAM, 27-W-USB-C-Netzteil, aktiv gekühltem Gehäuse, microSD für das System und externer USB-SSD (1 TB Ziel) für Docker- und Anwendungsdaten. Den Kühlkörper und Lüfter nach Anleitung des Gehäuses montieren. Vollständig headless, ab Erstinstallation und auch bei Wiederherstellung; kein Monitor, keine Tastatur oder Maus voraussetzen.

1. Raspberry Pi Imager auf Windows starten, Raspberry Pi 5 und Raspberry Pi OS (Legacy) Lite (64 Bit, Debian 12 Bookworm, Kernelserie 6.12) auswählen. Getestete Kombination: Imager 2.0.12 und Kernel 6.12.119.
2. microSD als Ziel wählen (Achtung: Ziel wird gelöscht). Hostname `home-server`, persönliches Linux-Konto, SSH und Zeitzone konfigurieren. Die Erstinstallation wurde mit Passwortanmeldung getestet; SSH-Schlüssel danach nachweislich einrichten, erst nach erfolgreicher zweiter Schlüsselsitzung Passwortanmeldung deaktivieren.
3. microSD einsetzen, zunächst ohne SSD booten. Ethernet und 27-W-Netzteil (5 V / 5 A) verwenden.
4. Über SSH anmelden; mit `findmnt /` und `lsblk -o NAME,SIZE,MODEL,TRAN,MOUNTPOINTS` kontrollieren, dass die microSD als Root-Dateisystem verwendet wird. Mit `free -h` den Arbeitsspeicher (8-GB-Modell) und mit `vcgencmd get_throttled` mögliche Stromversorgungs- oder Temperaturwarnungen prüfen.
5. Den Pi und gegebenenfalls Scanner mit demselben lokalen Netz verbinden. Das Referenznetz verwendet den dokumentierten Router; andere Router und Reservierungsverfahren sind Varianten und wurden nicht vollständig getestet. Ethernet bevorzugen; die Verfügbarkeit eines Ethernet-Anschlusses hängt von der Routergeneration ab. Falls möglich, im eigenen Router eine DHCP-Reservierung für den Pi einrichten. Unterstützt der Router diese nicht, zunächst die lokale IPv4-Adresse, Subnetzmaske, den DHCP-Bereich und das Gateway ermitteln; erst dann eine konfliktfreie statische Adresse außerhalb des DHCP-Pools konfigurieren, sofern das Netz dies ermöglicht. Vor einer Änderung einen automatischen Rückfall vorsehen; ist der DHCP-Bereich nicht zuverlässig bestimmbar, DHCP beibehalten. Keine pauschale IP-Adresse vorgeben. Eine stabile LAN-Adresse erleichtert Scanner, SSH-Notfallzugang und selektive Freigaben; Paperless selbst wird nur an Loopback gebunden. Siehe [Beispiel für feste DHCP-Zuweisung](https://fritz.com/apps/knowledge-base/FRITZ-Box-7590/201_netzwerkgerat-immer-die-gleiche-ip-adresse-von-fritz-box-zuweisen-lassen) und [Router / Ethernet](https://starlink.com/support/article/0b372c01-c692-8920-8396-ffb7f429aab1).

## Daten-SSD

Am Referenzgerät wurde eine vorhandene USB-SSD nach ausdrücklicher Freigabe gelöscht, mit GPT und einer ext4-Partition eingerichtet und per UUID unter `/srv/home-server` eingehängt. Der fstab-Eintrag verwendet `defaults,nofail,x-systemd.device-timeout=10s` und Dateisystemprüfung mit Pass 2. Nach Neustart war der ext4-Mount vorhanden und SSH erreichbar. `parted` meldete bei 1-MiB-Partitionsbeginn eine Abweichung von der vom USB-Gerät gemeldeten optimalen Ausrichtung; eine Auswirkung auf die Praxis wurde nicht gemessen.

**Einordnung der Ausrichtung:** Das Gerät meldet 512 Byte für logische, physische und minimale I/O-Größe, aber 33.553.920 Byte (65.535 Sektoren) als optimale I/O-Größe. `parted align-check minimal` besteht; `align-check optimal` scheitert, weil der Beginn bei Sektor 2.048 kein Vielfaches von 65.535 ist. Die [Kernel-Dokumentation](https://docs.kernel.org/6.9/admin-guide/abi-stable.html) beschreibt `optimal_io_size` als gemeldete Empfehlung für anhaltenden Durchsatz, nicht als Nachweis eines Dateisystemfehlers. Ein [Bericht über andere USB-SSD-Adapter](https://linux-blog.anracom.com/2018/12/05/linux-ssd-partition-alignment-problems-with-external-usb-to-sata-controllers-ii/) beobachtet denselben auffälligen Wert; ob die Meldung bei diesem Gerät sinnvoll ist, bleibt ungeklärt. Theoretisch ist ein Durchsatz- oder Schreibaufwand möglich, eine Auswirkung wurde nicht nachgewiesen. Empfehlung: bestehende 1-MiB-Ausrichtung beibehalten, nicht allein wegen dieser Meldung neu partitionieren. Eine Optimierung bedürfte eines konkreten Leistungsproblems und einer aussagekräftigen Messung.

Die Paketlisten wurden aktualisiert; bei der Prüfung standen keine Systempaket-Updates an. Uhrzeit synchronisiert, keine fehlgeschlagenen systemd-Units; Temperatur im Leerlauf 51 °C und `get_throttled=0x0`. Das sind Momentaufnahmen, keine Last- oder Langzeitabnahme. Ethernet und WLAN waren aktiv; SSH-Konfiguration und Netzwerkgeräte wurden nicht geändert. Die Stabilität der LAN-Adresse ist noch nicht nachgewiesen.

Beim eingesetzten Starlink-Router steht laut Betreiber keine DHCP-Reservierung zur Verfügung. Der DHCP-Adressbereich ließ sich aus dem Ethernet-Lease nicht zuverlässig bestimmen; deshalb blieb NetworkManager auf DHCP. Verfahren und Voraussetzung für eine mögliche spätere statische Konfiguration stehen unter [Netzwerk](../network/README.md).

Ein 20 Sekunden langer Test mit vier CPU-Prozessen ergab nach zehn Sekunden 62,6 °C, 7,5 GiB verfügbaren RAM und `get_throttled=0x0`. Das ist weder ein längerer Lasttest noch eine direkte elektrische Strommessung; SSD- und Netzwerkbelastung wurden dabei nicht abgenommen.

Ein anschließender zehnminütiger kombinierter Test nutzte vier CPU-Prozesse, 60 Zyklen mit jeweils 64 MiB synthetischen SSD-Daten samt `fsync` und anschließendem Datenvergleich sowie ICMP über Ethernet zum lokalen Gateway. Insgesamt wurden 3,75 GiB geschrieben; 598 Pings waren verlustfrei. Gemessen wurden maximal 68,1 °C, mindestens rund 7,38 GiB verfügbarer RAM und durchgehend `get_throttled=0x0`; Fehler beim Datenvergleich und Kernelwarnungen wurden nicht gemeldet. Die Testdatei wurde entfernt, Mount und Dienste liefen anschließend. Der Datenvergleich kann aus dem Dateisystem-Cache erfolgen; er beweist keinen vollständigen physischen Lesetest. Der Test ist weder eine direkte elektrische Strommessung noch eine Langzeit- oder Internetlastabnahme.

Nach kontrolliertem Herunterfahren und physischem Abziehen der SSD startete der Pi von der microSD; der Datenmount fehlte und das darunterliegende Verzeichnis blieb leer. SSH war über einen lokalen Schlüsselzugang erreichbar. Eine neue lokale SSH-Sitzung funktionierte auch bei angehaltenem Tailscale-Dienst; Tailscale wurde danach wieder gestartet. Damit ist dieser administrative Notfallzugang unter den getesteten Bedingungen nachgewiesen; die dauerhafte Stabilität der LAN-Adresse bleibt offen. Nach erneutem kontrolliertem Herunterfahren, Wiederanschließen der SSD und Start bestanden UUID-Prüfung und Dienstkontrolle; SSH, Tailscale, Docker und containerd waren aktiv, keine systemd-Unit war fehlgeschlagen.

- USB-SSD eindeutig anhand Modell, Größe und vorhandener Partitionen identifizieren, vor einer destruktiven Formatierung ausdrücklich freigeben lassen. Bereits vorhandene Daten bzw. OS-Testinstallation nicht blind löschen.
- SSD als ext4-Datenträger per UUID unter `/srv/home-server` einhängen (Beispielpfad für die Referenzinstallation). Keine Bootpartition erforderlich; Systemkarte nicht verändern. Datenmount nach Neustart verifizieren. System soll ohne SSD für Admin/SSH erreichbar bleiben.
- Docker-/Containerd-Daten, Anwendungsdaten, Import und Export auf der SSD; keine stillschweigende Ablage auf microSD. SSD-abhängige Dienste per Mountabhängigkeit und Prüfung des korrekten Mounts gegen Start ohne SSD absichern. Verzeichnisrechte für Betreiberkonto minimal einrichten. Fehlende/falsche SSD praktisch testen.
- Schreibintensive Anwendungsdaten und Logs auf SSD halten bzw. Logaufkommen begrenzen; Systemlogs für Diagnose erhalten. Kein unnötiges Hardening der Systemkarte.

### Wiederherstellung des Datenmounts

Die folgenden Schritte beschreiben die Referenzkonfiguration; ein vollständiger Neuaufbau auf einem zweiten System wurde noch nicht durchgespielt. Zuerst mit `lsblk -o NAME,SIZE,MODEL,TRAN,FSTYPE,UUID,MOUNTPOINTS` und `findmnt /` Systemkarte und SSD eindeutig unterscheiden. Eine vorhandene Daten-SSD für eine Wiederherstellung **nicht** formatieren. Bei einer neuen oder zu löschenden SSD nur nach ausdrücklicher Freigabe mit `parted` eine GPT-Partitionstabelle und eine ext4-Partition ab 1 MiB anlegen und diese mit `mkfs.ext4` formatieren; das zerstört vorhandene Daten. Die zugehörigen Gerätenamen vor jedem destruktiven Befehl am tatsächlichen System prüfen.

Die UUID der richtigen ext4-Partition mit `sudo blkid` ermitteln, `sudo install -d -m 755 /srv/home-server` ausführen und genau einen Eintrag in `/etc/fstab` anlegen:

```fstab
UUID=UUID-DER-SSD /srv/home-server ext4 defaults,nofail,x-systemd.device-timeout=10s 0 2
```

Den Platzhalter lokal ersetzen, `sudo systemctl daemon-reload` und `sudo mount /srv/home-server` ausführen und `findmnt -M /srv/home-server -o TARGET,SOURCE,FSTYPE,UUID` mit der ermittelten UUID vergleichen. Erst danach die [Docker-Mountsperre](../docker/README.md) einrichten. Nach Neustarts mit und ohne SSD Root-Dateisystem, SSH, Mount und Dienstzustände erneut praktisch prüfen; eine leere Partition ersetzt keine Datenwiederherstellung.

## Grundprüfung

System mit `sudo apt update && sudo apt full-upgrade` kontrolliert aktualisieren; Neustart und SSH-Schlüsselzugang prüfen. microSD-Boot mit/ohne SSD, RAM, Stromversorgung, Temperatur, SSD-Mount und stabilen Netzwerkzugang verifizieren. WLAN erst nach verifiziertem Ethernet-Zugang kontrolliert deaktivieren, falls Ethernet-only gewünscht. Backup benötigt ein separates Medium; siehe [Backup](../../backup/README.md).

Trixie/6.18 zeigte zuvor unvollständige Erstkonfiguration und reproduzierbare Paketverluste; deaktiviertes EEE verbesserte die Messungen. Bookworm/6.12 zeigte in der Zwischenabnahme verlustfreie Kurztests ohne manuellen EEE-Workaround. Keine abschließende Ursachenfeststellung oder Langzeitfreigabe. Details: [Issue #1](https://github.com/AxelFinger/paperless-home/issues/1), [Imager #1709](https://github.com/raspberrypi/rpi-imager/issues/1709), [Kernel #7511](https://github.com/raspberrypi/linux/issues/7511).

Weitere Einrichtung: [Netzwerk](../network/README.md), [Sicherheit](../security/README.md), [Docker](../docker/README.md).
