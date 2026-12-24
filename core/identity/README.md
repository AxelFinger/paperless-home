# Anmeldung und Rechte – Version 1.0

**Status:** Native Paperless-Anmeldung mit separatem technischem Administratorkonto getestet. Remote-User-Machbarkeit und zweite Identität bleiben offen (Issue #7); kein separater Identitätsdienst.

Ziel sind zwei persönliche Tailscale-Identitäten mit MFA beim Identitätsanbieter; derzeit ist nur eine eingerichtet. Serve kann den Login des Aufrufers an das lokale Backend liefern. Paperless unterstützt Remote-User-Authentifizierung mit konfigurierbarem Header; diese Funktion ist derzeit deaktiviert. Ein nicht angemeldeter API-Aufruf mit manipuliertem Identitätsheader erhielt über Serve und über Loopback jeweils HTTP 401. Dies prüft die sichere native Ausgangslage, nicht die Sicherheit einer später aktivierten Header-Anmeldung.

## Testplan

1. Tailnet-Grants auf zwei zugelassene Identitäten begrenzen. Getrennte normale Anwendungskonten und technisches Administratorkonto vorbereiten. Eindeutige Zuordnung des tatsächlichen Login-Headers zu den vorhandenen Konten erproben; keine unbekannten Identitäten oder zusätzlichen Rechte freigeben. Getaggte Client-Geräte liefern keinen Benutzerheader.
2. Paperless-Testinstanz ausschließlich an Loopback veröffentlichen; aus LAN und Tailnet nicht direkt erreichbar. Tailscale Serve als einziger normaler Einstieg. Erst dann Remote-User-Authentifizierung in der gewählten Paperless-Version prüfen (`PAPERLESS_ENABLE_HTTP_REMOTE_USER`, `PAPERLESS_HTTP_REMOTE_USER_HEADER_NAME`; Kandidat `HTTP_TAILSCALE_USER_LOGIN`). Header für API nicht pauschal aktivieren. Kein produktiver Einsatz vor erfolgreichen Tests.
3. Je Konto automatische Anmeldung und Objekt-/Freigaberechte mit Testdokumenten prüfen. Unbekannte/fehlende Identität, manipulierte Header, direkte Zugriffe, Gerätewiderruf, Logout/Sitzungsdauer und technische Administration prüfen.
4. Lokalen administrativen Notfallzugang ohne Tailscale mit SSH-Schlüssel, geschütztem lokalem Tunnel und separatem Administratorkonto praktisch erproben. Wiederherstellung der Kontenzuordnung, VPN-Registrierung und Zugangsdaten dokumentieren.
5. Falls Auto-Login nicht sicher oder zuverlässig unterstützt wird, private HTTPS-Verbindung und die native Anmeldung verwenden. Keine Eigenentwicklung oder zusätzliche IdP-Infrastruktur allein dafür.

Weitere Anwendungen werden erst bei Bedarf einzeln bewertet. Lokale Identitäten und Berechtigungen bleiben immer erhalten.

Quellen: [Tailscale Serve](https://tailscale.com/docs/features/tailscale-serve) · [Paperless-Konfiguration](https://docs.paperless-ngx.com/configuration/)
