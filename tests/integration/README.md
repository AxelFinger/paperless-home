# Integrationstests – Version 1.0

Teilprüfungen für SSD-Mount, Neustart, Tailscale, lokalen SSH-Notfallzugang, Paperless mit synthetischen Dokumenten und Objektberechtigungen wurden durchgeführt; Einzelheiten und Grenzen stehen in [Host](../../core/host/README.md), [Paperless](../../modules/paperless/README.md) und [Identität](../../core/identity/README.md). Eine vollständige Integrationsabnahme ist noch nicht erfolgt.

Der physische SSD-Ausfall und Wiederanlauf mit installierter Paperless-Anwendung wurde mit synthetischen Daten geprüft; Details stehen in der [Paperless-Anleitung](../../modules/paperless/README.md). Offen sind unter anderem stabile LAN-Adresse, zweites Tailscale-Konto, beide Scannerprofile, Zugang über Mobilfunk, Gerätewiderruf, betriebssichere Fehlerbehandlung der Importregeln, Backup/Restore, vollständiger Neuaufbau und ein realistischer Scanlasttest.
