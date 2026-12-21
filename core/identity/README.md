# Anmeldung und Rechte – Version 1.0

**Status:** Machbarkeitstest offen (Issue #7). Kein separater Identitätsdienst.

Tailscale authentifiziert zwei persönliche Identitäten mit MFA beim Identitätsanbieter. Serve liefert den Login des Aufrufers an das lokale Backend. Paperless unterstützt Remote-User-Authentifizierung mit konfigurierbarem Header.

## Testplan

1. Tailnet-Grants auf zwei zugelassene Identitäten begrenzen. Getrennte normale Anwendungskonten und technisches Administratorkonto vorbereiten. Eindeutige Zuordnung des tatsächlichen Login-Headers zu den vorhandenen Konten erproben; keine unbekannten Identitäten oder zusätzlichen Rechte freigeben. Getaggte Client-Geräte liefern keinen Benutzerheader.
2. Paperless-Testinstanz ausschließlich an Loopback veröffentlichen; aus LAN und Tailnet nicht direkt erreichbar. Tailscale Serve als einziger normaler Einstieg. Erst dann Remote-User-Authentifizierung in der gewählten Paperless-Version prüfen (`PAPERLESS_ENABLE_HTTP_REMOTE_USER`, `PAPERLESS_HTTP_REMOTE_USER_HEADER_NAME`; Kandidat `HTTP_TAILSCALE_USER_LOGIN`). Header für API nicht pauschal aktivieren. Kein produktiver Einsatz vor erfolgreichen Tests.
3. Je Konto automatische Anmeldung und Objekt-/Freigaberechte mit Testdokumenten prüfen. Unbekannte/fehlende Identität, manipulierte Header, direkte Zugriffe, Gerätewiderruf, Logout/Sitzungsdauer und technische Administration prüfen.
4. Lokalen administrativen Notfallzugang ohne Tailscale mit SSH-Schlüssel, geschütztem lokalem Tunnel und separatem Administratorkonto praktisch erproben. Wiederherstellung der Kontenzuordnung, VPN-Registrierung und Zugangsdaten dokumentieren.
5. Falls Auto-Login nicht sicher oder zuverlässig unterstützt wird, private HTTPS-Verbindung und die native Anmeldung verwenden. Keine Eigenentwicklung oder zusätzliche IdP-Infrastruktur allein dafür.

Weitere Anwendungen werden erst bei Bedarf einzeln bewertet. Lokale Identitäten und Berechtigungen bleiben immer erhalten.

Quellen: [Tailscale Serve](https://tailscale.com/docs/features/tailscale-serve) · [Paperless-Konfiguration](https://docs.paperless-ngx.com/configuration/)
