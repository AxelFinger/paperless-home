# Einfache Fehlerüberwachung

Version 1.0 benötigt keinen separaten Monitoring-Stack. Der lokale systemd-Timer `home-server-check.timer` prüft täglich und nach dem Start SSH, Tailscale, Docker und containerd, den UUID-geprüften SSD-Mount, fehlgeschlagene systemd-Units sowie die Belegung von Systemkarte und SSD. Ab 90 % Belegung schlägt der Check fehl. Die Ausgabe steht im Journal; ein Fehler ist über die fehlgeschlagene Service-Unit sichtbar. Es gibt keine automatische Benachrichtigung: Die Administration muss den Status regelmäßig selbst ansehen.

Auf dem Referenzsystem wurde ein gestoppter Docker-Dienst erkannt; nach dessen Neustart war der Check wieder erfolgreich. Eine in einem isolierten Mount-Namespace fehlende SSD wurde ebenfalls erkannt. Das Backup ist noch nicht eingerichtet; Backup-Alter und freier Platz des Backup-Mediums werden deshalb ausdrücklich **nicht** überwacht. Nach Einrichtung von Issue #4 muss diese Prüfung ergänzt und mit fehlendem bzw. vollem Medium und veraltetem Backup praktisch getestet werden.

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
