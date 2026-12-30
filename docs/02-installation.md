# Installation – Version 1.0

Die Referenzinstallation ist eingerichtet. Die folgende Reihenfolge verweist auf die vorhandenen Bausteine für einen Nachbau; ein vollständiger Host-Neuaufbau wurde nicht durchgeführt und ist keine V1.0-Voraussetzung. Getestete Einzelschritte und Betreiberangaben sind in den jeweiligen Dokumenten gekennzeichnet.

1. [Host](../core/host/README.md), [Netzwerk](../core/network/README.md), [Sicherheit](../core/security/README.md), [Docker](../core/docker/README.md) und [Tailscale](../core/tailscale/README.md).
2. [Paperless](../modules/paperless/README.md), [HTTPS](../core/reverse-proxy/README.md), [native Anmeldung](../core/identity/README.md) und persönliche Konten.
3. [Scanner](03-scanner.md), [Dokumentenverwaltung](04-dokumentenverwaltung.md) und die [Netzlaufwerke](05-backup-und-restore.md#netzlaufwerke-und-mountschutz). Für Einrichtungstests synthetische Daten verwenden.
4. [Backup/Restore](05-backup-und-restore.md) und [Fehlerüberwachung](../core/monitoring/README.md); technische Rechte- und Restore-Grundabnahme.
5. Dokumentierte Ergebnisse und [Abnahme](../tests/README.md) berücksichtigen. Alltagstests laufen im Betrieb. Fernzugriffstests und Fertigstellung des vorhandenen KI-Piloten gehören zu V1.1 (Issue #10).

Keine weiteren Module oder Identitätsserver als Freigabevoraussetzung. [Gesamtarchitektur](00-plattformarchitektur.md).
