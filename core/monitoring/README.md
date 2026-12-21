# Einfaches Monitoring

**Status:** Konzept, Werkzeug noch offen.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Installation und Umfang

Nach Host/Docker und Backup-Grundlage ein schlankes vorhandenes Werkzeug oder vorhandene Gesundheitschecks verwenden. Sichtbar machen: Dienst verfügbar, CPU/RAM, SSD-/Backup-Kapazität, Temperatur, Backup-Alter und Fehler. Keine aufwendige SIEM-/IDS-Infrastruktur. Keine Zugangsdaten, personenbezogenen Dokumente oder unnötige personenbezogene Logs erfassen.

## Prüfung und Betrieb

Ausfall eines Diensts, volle/fehlende Backup-Karte, fehlerhaften Sicherungslauf und Neustart simulieren. Statusdaten nur lesend und rollenabhängig ans [Portal](../../modules/portal/README.md) liefern, kein Docker-Socket im Portal. Konfiguration sichern; flüchtige Messdaten müssen nicht vollständig restauriert werden. Konkrete Installation nach Toolwahl ergänzen.
