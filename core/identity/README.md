# Anmeldung und Rechte – Version 1.0

**Status:** Native Paperless-Anmeldung mit separatem technischem Administratorkonto getestet. Remote-User-Machbarkeit und zweite Identität bleiben offen (Issue #7); kein separater Identitätsdienst.

Ziel sind zwei persönliche Tailscale-Identitäten; derzeit ist nur eine eingerichtet. MFA ist für die Administration verpflichtend, für das zweite persönliche Konto empfohlen. Benutzer und Geräte benötigen administrative Freigabe; für die drei vorgesehenen Geräte soll der Geräte-Schlüsselablauf deaktiviert werden. Diese Änderungen sind noch nicht als umgesetzt nachgewiesen. Serve kann den Login des Aufrufers an das lokale Backend liefern. Paperless unterstützt Remote-User-Authentifizierung mit konfigurierbarem Header; diese Funktion ist derzeit deaktiviert. Ein nicht angemeldeter API-Aufruf mit manipuliertem Identitätsheader erhielt über Serve und über Loopback jeweils HTTP 401. Dies prüft die sichere native Ausgangslage, nicht die Sicherheit einer später aktivierten Header-Anmeldung.

**Befund zur nativen Remote-User-Funktion:** Die installierte Version 3.6.2 verwendet Djangos `RemoteUserBackend`. In einem separaten Testprozess mit zurückgerollten Datenbankänderungen wurde ein bereits vorhandener Benutzer anhand eines synthetischen Headers angemeldet, ein frischer Request ohne Header blieb unangemeldet. Ein unbekannter Header legte jedoch automatisch ein neues Konto an und meldete es an. Außerdem blieb eine bestehende Sitzung bei anschließend fehlendem Header erhalten. Ein unmittelbar an das Backend übermittelter manipulierter Admin-Header erzeugte in dieser isolierten Simulation eine Admin-Sitzung; der Test umging Serve und beweist keinen Zugriff aus dem Tailnet. Das synthetische unbekannte Konto wurde zurückgerollt.

Die automatische Anlage unbekannter Konten widerspricht der verbindlichen Anforderung. Deshalb bleibt Remote User für Web und API deaktiviert und die getestete native Anmeldung erhalten. [Tailscale Serve](https://tailscale.com/docs/features/tailscale-serve) entfernt laut Dokumentation eingehende Identitätsheader vor dem Setzen eigener Werte; eine Ende-zu-Ende-Abnahme der automatischen Anmeldung, eindeutige Kontozuordnung, Logout, Gerätewiderruf und zweite Identität sind damit nicht erbracht. Keine selbst entwickelte Authentifizierung als Ersatz einführen.

## Testplan

1. Tailnet-Grants auf zwei zugelassene Identitäten begrenzen. Getrennte normale Anwendungskonten und technisches Administratorkonto vorbereiten. Eindeutige Zuordnung des tatsächlichen Login-Headers zu den vorhandenen Konten erproben; keine unbekannten Identitäten oder zusätzlichen Rechte freigeben. Getaggte Client-Geräte liefern keinen Benutzerheader.
2. Paperless-Testinstanz ausschließlich an Loopback veröffentlichen; aus LAN und Tailnet nicht direkt erreichbar. Tailscale Serve als einziger normaler Einstieg. Erst dann Remote-User-Authentifizierung in der gewählten Paperless-Version prüfen (`PAPERLESS_ENABLE_HTTP_REMOTE_USER`, `PAPERLESS_HTTP_REMOTE_USER_HEADER_NAME`; Kandidat `HTTP_TAILSCALE_USER_LOGIN`). Header für API nicht pauschal aktivieren. Kein produktiver Einsatz vor erfolgreichen Tests.
3. Je Konto automatische Anmeldung und Objekt-/Freigaberechte mit Testdokumenten prüfen. Unbekannte/fehlende Identität, manipulierte Header, direkte Zugriffe, Gerätewiderruf, Logout/Sitzungsdauer und technische Administration prüfen.
4. Lokalen administrativen Notfallzugang ohne Tailscale mit SSH-Schlüssel, geschütztem lokalem Tunnel und separatem Administratorkonto praktisch erproben. Wiederherstellung der Kontenzuordnung, VPN-Registrierung und Zugangsdaten dokumentieren.
5. Falls Auto-Login nicht sicher oder zuverlässig unterstützt wird, private HTTPS-Verbindung und die native Anmeldung verwenden. Keine Eigenentwicklung oder zusätzliche IdP-Infrastruktur allein dafür.

Weitere Anwendungen werden erst bei Bedarf einzeln bewertet. Lokale Identitäten und Berechtigungen bleiben immer erhalten.

Quellen: [Tailscale Serve](https://tailscale.com/docs/features/tailscale-serve) · [Paperless-Konfiguration](https://docs.paperless-ngx.com/configuration/)
