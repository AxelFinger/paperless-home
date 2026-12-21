# Host – Raspberry Pi OS

**Status:** Installationsentwurf aus der bisherigen Planung, Praxistest offen.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Raspberry Pi

Zielhardware: Raspberry Pi 5 mit 8 GB RAM, 27-W-USB-C-Netzteil, aktiv gekühltem Gehäuse und externer USB-SSD (1 TB). Den Kühlkörper und Lüfter nach Anleitung des Gehäuses montieren. Die microSD-Karte dient anschließend ausschließlich der Datensicherung; kein Betriebssystem auf der microSD.

1. Raspberry Pi Imager auf Windows starten, Raspberry Pi 5 und Raspberry Pi OS Lite (64 Bit) auswählen.
2. USB-SSD als Ziel wählen (Achtung: Ziel wird gelöscht). Hostname `home-server`, persönliches Linux-Konto, SSH mit Schlüssel und Zeitzone konfigurieren.
3. SSD an einen blauen USB-3-Port anschließen, microSD entfernen und booten. Bei Bedarf den USB-Boot im EEPROM über Raspberry Pi Imager vorbereiten. Das 27-W-Netzteil (5 V / 5 A) verwenden und die Backup-microSD erst nach dem erfolgreichen SSD-Boot einsetzen.
4. Über SSH anmelden; mit `findmnt /` und `lsblk -o NAME,SIZE,MODEL,TRAN,MOUNTPOINTS` kontrollieren, dass die SSD verwendet wird. Mit `free -h` den Arbeitsspeicher (8-GB-Modell) und mit `vcgencmd get_throttled` mögliche Stromversorgungs- oder Temperaturwarnungen prüfen.
5. Den Pi und gegebenenfalls Scanner mit demselben lokalen Netz verbinden. Die Anleitung gilt gleichermaßen für FRITZ!Box, Starlink und andere Heimrouter. Ethernet bevorzugen; bei Starlink hängt die Verfügbarkeit eines Ethernet-Anschlusses von der Routergeneration ab. Falls möglich, im Router eine DHCP-Reservierung für den Pi einrichten (bei einer FRITZ!Box beispielsweise in den Eigenschaften des Netzwerkgeräts unter Heimnetz → Netzwerk). Unterstützt der Router diese nicht, zunächst die lokale IPv4-Adresse, Subnetzmaske, den DHCP-Bereich und das Gateway ermitteln; erst dann eine konfliktfreie statische Adresse außerhalb des DHCP-Pools konfigurieren, sofern das Netz dies ermöglicht. Keine pauschale IP-Adresse vorgeben. Eine stabile LAN-Adresse erleichtert Scanner, SSH-Notfallzugang und selektive Freigaben; Paperless selbst wird nur an Loopback gebunden. Siehe [FRITZ!Box: feste DHCP-Zuweisung am Beispiel der 7590](https://fritz.com/apps/knowledge-base/FRITZ-Box-7590/201_netzwerkgerat-immer-die-gleiche-ip-adresse-von-fritz-box-zuweisen-lassen) und [Starlink-Router / Ethernet](https://starlink.com/support/article/0b372c01-c692-8920-8396-ffb7f429aab1).

## Grundprüfung

System mit `sudo apt update && sudo apt full-upgrade` aktualisieren; Neustart und SSH-Schlüsselzugang prüfen. SSD-Boot, RAM, Stromversorgung, Temperatur und stabilen Netzwerkzugang verifizieren. Backup-Karte erst danach einsetzen, siehe [Backup](../../backup/README.md). Hardware-Abnahme: [Issue #1](https://github.com/AxelFinger/paperless-home/issues/1).

Weitere Einrichtung: [Netzwerk](../network/README.md), [Sicherheit](../security/README.md), [Docker](../docker/README.md).
