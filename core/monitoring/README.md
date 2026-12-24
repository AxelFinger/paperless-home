# Einfache Fehlerüberwachung

Version 1.0 benötigt keinen separaten Monitoring-Stack. Der lokale systemd-Timer `home-server-check.timer` prüft täglich und nach dem Start SSH, Tailscale, Docker und containerd, den UUID-geprüften SSD-Mount, fehlgeschlagene systemd-Units sowie die Belegung von Systemkarte und SSD. Ab 90 % Belegung schlägt der Check fehl. Die Ausgabe steht im Journal; ein Fehler ist über die fehlgeschlagene Service-Unit sichtbar. Es gibt keine automatische Benachrichtigung: Die Administration muss den Status regelmäßig selbst ansehen.

Auf dem Referenzsystem wurde ein gestoppter Docker-Dienst erkannt; nach dessen Neustart war der Check wieder erfolgreich. Eine in einem isolierten Mount-Namespace fehlende SSD wurde ebenfalls erkannt. Zusätzlich prüft der Check den Backup-Mount und dessen UUID, Belegung ab 90 %, den Zeitstempel der letzten erfolgreichen Sicherung (höchstens acht Tage) und einen seither fehlgeschlagenen Lauf. Fehlendes beziehungsweise falsches Medium, ein fehlgeschlagener Sicherungsversuch und ein veralteter Zeitstempel wurden simuliert. Ein tatsächlich voller Datenträger und das automatische tägliche Auslösen des Checks sind noch nicht praktisch geprüft.

## Installation und Betrieb

Aus diesem Verzeichnis die vorhandenen Systemmittel verwenden:

```sh
sudo install -m 755 home-server-check /usr/local/sbin/home-server-check
sudo install -m 644 home-server-check.service home-server-check.timer /etc/systemd/system/
sudo systemd-analyze verify /etc/systemd/system/home-server-check.service /etc/systemd/system/home-server-check.timer
sudo systemctl daemon-reload
sudo systemctl enable --now home-server-check.timer
sudo systemctl start home-server-check.service
sudo systemctl status home-server-check.timer home-server-check.service
sudo journalctl -u home-server-check.service -n 50 --no-pager
```

Voraussetzung ist die [UUID-Prüfung der Daten-SSD](../docker/README.md). Der Timer wurde installiert und der Check manuell aufgerufen; das automatische tägliche Auslösen und die Prüfung nach Neustart sind noch gesondert abzunehmen. Ein erfolgreicher Check ersetzt weder Backup noch einen Wiederherstellungstest.
