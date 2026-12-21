# Installation – zentraler Einstieg

Die bisherige gemeinsame Installationsanleitung ist jetzt in die jeweiligen Komponenten-READMEs aufgeteilt. Die vorhandene Paperless-Konfiguration ist ins Fachmodul verschoben, aber noch nicht produktiv freigegeben.

## Reihenfolge

1. [Host / Raspberry Pi](../core/host/README.md)
2. [Netzwerk](../core/network/README.md), [Sicherheit](../core/security/README.md), [Docker](../core/docker/README.md)
3. [Tailscale](../core/tailscale/README.md)
4. [SSO/ZFA](../core/identity/README.md) und [privates HTTPS](../core/reverse-proxy/README.md)
5. [Backup/Restore](../backup/README.md), [Monitoring](../core/monitoring/README.md)
6. [Paperless](../modules/paperless/README.md) und optional [Scanner](03-scanner.md)
7. [Nextcloud](../modules/nextcloud/README.md)
8. [Jellyfin](../modules/jellyfin/README.md)
9. [Portal](../modules/portal/README.md)
10. [Abnahme](../tests/README.md)

Die Komponenten-READMEs unterscheiden vorhandene Testanleitungen von noch offenen Entscheidungen. Nicht mit produktiven Daten beginnen, bevor der Pflichtkern und Wiederherstellung geprüft sind. [Gesamtarchitektur](00-plattformarchitektur.md).
