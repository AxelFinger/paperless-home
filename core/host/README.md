# Host – Raspberry Pi OS

**Status:** Headless-Boot von microSD und kurze Netzwerktests erfolgreich (23.12.2026); SSD-Datenmount, Neustart-/Lastabnahme und restliche Installation offen.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Raspberry Pi

Zielhardware: Raspberry Pi 5 mit 8 GB RAM, 27-W-USB-C-Netzteil, aktiv gekühltem Gehäuse, microSD für das System und externer USB-SSD (1 TB Ziel) für Docker- und Anwendungsdaten. Den Kühlkörper und Lüfter nach Anleitung des Gehäuses montieren. Vollständig headless, ab Erstinstallation und auch bei Wiederherstellung; kein Monitor, keine Tastatur oder Maus voraussetzen.

1. Raspberry Pi Imager auf Windows starten, Raspberry Pi 5 und Raspberry Pi OS (Legacy) Lite (64 Bit, Debian 12 Bookworm, Kernelserie 6.12) auswählen. Getestete Kombination: Imager 2.0.12 und Kernel 6.12.119.
2. microSD als Ziel wählen (Achtung: Ziel wird gelöscht). Hostname `home-server`, persönliches Linux-Konto, SSH und Zeitzone konfigurieren. Die Erstinstallation wurde mit Passwortanmeldung getestet; SSH-Schlüssel danach nachweislich einrichten, erst nach erfolgreicher zweiter Schlüsselsitzung Passwortanmeldung deaktivieren.
3. microSD einsetzen, zunächst ohne SSD booten. Ethernet und 27-W-Netzteil (5 V / 5 A) verwenden.
4. Über SSH anmelden; mit `findmnt /` und `lsblk -o NAME,SIZE,MODEL,TRAN,MOUNTPOINTS` kontrollieren, dass die microSD als Root-Dateisystem verwendet wird. Mit `free -h` den Arbeitsspeicher (8-GB-Modell) und mit `vcgencmd get_throttled` mögliche Stromversorgungs- oder Temperaturwarnungen prüfen.
5. Den Pi und gegebenenfalls Scanner mit demselben lokalen Netz verbinden. Die Anleitung gilt gleichermaßen für FRITZ!Box, Starlink und andere Heimrouter. Ethernet bevorzugen; bei Starlink hängt die Verfügbarkeit eines Ethernet-Anschlusses von der Routergeneration ab. Falls möglich, im Router eine DHCP-Reservierung für den Pi einrichten (bei einer FRITZ!Box beispielsweise in den Eigenschaften des Netzwerkgeräts unter Heimnetz → Netzwerk). Unterstützt der Router diese nicht, zunächst die lokale IPv4-Adresse, Subnetzmaske, den DHCP-Bereich und das Gateway ermitteln; erst dann eine konfliktfreie statische Adresse außerhalb des DHCP-Pools konfigurieren, sofern das Netz dies ermöglicht. Keine pauschale IP-Adresse vorgeben. Eine stabile LAN-Adresse erleichtert Scanner, SSH-Notfallzugang und selektive Freigaben; Paperless selbst wird nur an Loopback gebunden. Siehe [FRITZ!Box: feste DHCP-Zuweisung am Beispiel der 7590](https://fritz.com/apps/knowledge-base/FRITZ-Box-7590/201_netzwerkgerat-immer-die-gleiche-ip-adresse-von-fritz-box-zuweisen-lassen) und [Starlink-Router / Ethernet](https://starlink.com/support/article/0b372c01-c692-8920-8396-ffb7f429aab1).

## Daten-SSD (noch nicht eingerichtet)

- USB-SSD eindeutig anhand Modell, Größe und vorhandener Partitionen identifizieren, vor einer destruktiven Formatierung ausdrücklich freigeben lassen. Bereits vorhandene Daten bzw. OS-Testinstallation nicht blind löschen.
- SSD als ext4-Datenträger per UUID unter `/srv/home-server` einhängen (Beispielpfad für die Referenzinstallation). Keine Bootpartition erforderlich; Systemkarte nicht verändern. Datenmount nach Neustart verifizieren. System soll ohne SSD für Admin/SSH erreichbar bleiben.
- Docker-/Containerd-Daten, Anwendungsdaten, Import und Export auf der SSD; keine stillschweigende Ablage auf microSD. SSD-abhängige Dienste per Mountabhängigkeit und Prüfung des korrekten Mounts gegen Start ohne SSD absichern. Verzeichnisrechte für Betreiberkonto minimal einrichten. Fehlende/falsche SSD praktisch testen.
- Schreibintensive Anwendungsdaten und Logs auf SSD halten bzw. Logaufkommen begrenzen; Systemlogs für Diagnose erhalten. Kein unnötiges Hardening der Systemkarte.

## Grundprüfung

System mit `sudo apt update && sudo apt full-upgrade` kontrolliert aktualisieren; Neustart und SSH-Schlüsselzugang prüfen. microSD-Boot mit/ohne SSD, RAM, Stromversorgung, Temperatur, SSD-Mount und stabilen Netzwerkzugang verifizieren. WLAN erst nach verifiziertem Ethernet-Zugang kontrolliert deaktivieren, falls Ethernet-only gewünscht. Backup benötigt ein separates Medium; siehe [Backup](../../backup/README.md).

Trixie/6.18 zeigte zuvor unvollständige Erstkonfiguration und reproduzierbare Paketverluste; deaktiviertes EEE verbesserte die Messungen. Bookworm/6.12 zeigte in der Zwischenabnahme verlustfreie Kurztests ohne manuellen EEE-Workaround. Keine abschließende Ursachenfeststellung oder Langzeitfreigabe. Details: [Issue #1](https://github.com/AxelFinger/paperless-home/issues/1), [Imager #1709](https://github.com/raspberrypi/rpi-imager/issues/1709), [Kernel #7511](https://github.com/raspberrypi/linux/issues/7511).

Weitere Einrichtung: [Netzwerk](../network/README.md), [Sicherheit](../security/README.md), [Docker](../docker/README.md).
