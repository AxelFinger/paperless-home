# Basis für Version 1.0

1. [Host / Raspberry Pi OS](host/README.md)
2. [Netzwerk](network/README.md), [Sicherheit](security/README.md), [Docker Compose](docker/README.md)
3. [Tailscale](tailscale/README.md)
4. [Paperless](../modules/paperless/README.md) mit [privatem HTTPS](reverse-proxy/README.md) und [Anmeldung](identity/README.md)
5. [Backup/Restore](../backup/README.md), [einfache Fehlerüberwachung](monitoring/README.md)

Nur notwendige Komponenten installieren. Kein separater Identity Provider, zusätzlicher Reverse Proxy oder Monitoring-Stack als Voraussetzung. Testinstanzen mit synthetischen Daten sind vor Grundabnahme zulässig; echte Daten erst nach Rechte- und Restore-Test.
