# Home-Portal – zentrale PWA

**Status:** Geplantes Modul, vorhandenes Dashboard als Basis zuerst prüfen.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Voraussetzungen

[SSO/ZFA](../../core/identity/README.md), privater HTTPS-Einstieg, [Monitoring](../../core/monitoring/README.md); sonstige Fachmodule optional.

## Installation (nach Auswahl der Basis)

1. Bestehende Open-Source-Dashboards/PWA-Tauglichkeit bewerten, nur fehlende Integrationsfunktionen ergänzen. Eigenes Modul und lesende Statusschnittstellen.
2. SSO und Rollen integrieren, Modulregistrierung für installierte Dienste und Benutzerrechte definieren; keine fremden Daten, kein Docker-Socket und keine TOTP-Secrets.
3. Links in Dienste/native Apps, gemeinsame Termine, neue berechtigte Dokumente, System-/Backup-Status. Keine Nachimplementierung der Fachfunktionen.
4. Auf Android/iOS im Browser öffnen und als Startbildschirm-App hinzufügen (plattformabhängig), Desktop-Browser prüfen.

## Betrieb/Restore

Fehlende, gestoppte und nicht berechtigte Module ausblenden bzw. Status nur berechtigt anzeigen. Portal-Ausfall darf Fachfunktionen nicht blockieren. Registrierung, Konfiguration und minimal notwendige Secrets sichern, Restore prüfen. Konkrete Installationsschritte nach Technologieentscheidung in [Issue #8](https://github.com/AxelFinger/paperless-home/issues/8).
