# Zentrale Identität – SSO und ZFA

**Status:** Pflichtkern. Softwareauswahl und Installationskommandos noch offen.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Voraussetzungen

[Host/Docker](../docker/README.md), [Sicherheit](../security/README.md), [Tailscale](../tailscale/README.md), privater HTTPS-Einstieg. Kein zirkulärer Zwang zu einem bereits laufenden Anwendungs-IdP, um den VPN-Notfallzugang zu erreichen.

## Installation (nach Produktauswahl)

1. Authelia, Authentik, Keycloak und ggf. schlankere Kandidaten anhand ARM64, RAM, Wartung, OIDC und tatsächlicher Client-Kompatibilität bewerten.
2. Eigenständiges Compose-Projekt mit separaten Daten/Netzen, lokale Benutzer- und Adminrollen sowie MFA einrichten. TOTP über separaten Authenticator oder Passkeys; kein Secret im Portal.
3. Paperless, Nextcloud, Jellyfin und Portal per unterstützten Verfahren integrieren; direkte Zugriffe dürfen SSO nicht umgehen. Lokale Anwendungsidentitäten, Browser-Sitzungen und native Clients prüfen; dienstseitige Rechte beibehalten.
4. App-spezifische widerrufbare Zugangsdaten für notwendige Hintergrunddienste dokumentieren, Notfallzugang und Wiederherstellungscodes unabhängig sichern.

## Betrieb/Restore/Abnahme

SSO, MFA, Rollen, Sperrungen, Zeitablauf, lokale Nutzung bei VPN-Ausfall und sichere Notfallanmeldung positiv/negativ prüfen. Konsistentes Backup der Identitätsdaten, Konfiguration und Schlüssel auf leerer Instanz wiederherstellen, bevor produktive Daten genutzt werden. Konkrete Produktinstallation wird in [Issue #7](https://github.com/AxelFinger/paperless-home/issues/7) nachgetragen. Keine stillschweigende Ausnahme von AUTH-01 bis AUTH-11.
