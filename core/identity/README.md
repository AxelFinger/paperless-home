# Anmeldung und Rechte – Version 1.0

**Status:** Native Paperless-Anmeldung mit getrennten persönlichen Konten und separatem technischem Administratorkonto getestet und für V1.0 akzeptiert. Der Betreiber bestätigt den eingerichteten zweiten Tailscale-Zugang und die Gerätefreigaben; die Policy wurde beim letzten Abgleich nicht unabhängig eingesehen. Kein separater Identitätsdienst und keine SSO-Voraussetzung.

Zwei persönliche Tailscale-Identitäten sind laut Betreiber eingerichtet. MFA ist für die Administration verpflichtend, für das zweite persönliche Konto empfohlen. Benutzer und Geräte benötigen administrative Freigabe; für die drei vorgesehenen Geräte soll der Geräte-Schlüsselablauf deaktiviert werden. Dessen tatsächlicher Stand wurde zuletzt nicht unabhängig geprüft. Die untersuchte Paperless-Remote-User-Funktion ist deaktiviert. Ein nicht angemeldeter API-Aufruf mit manipuliertem Identitätsheader erhielt über Serve und über Loopback jeweils HTTP 401; dies prüft die native Ausgangslage, nicht eine spätere Header-Anmeldung.

**Befund zur nativen Remote-User-Funktion:** Die installierte Version 3.6.2 verwendet Djangos `RemoteUserBackend`. In einem separaten Testprozess mit zurückgerollten Datenbankänderungen wurde ein bereits vorhandener Benutzer anhand eines synthetischen Headers angemeldet, ein frischer Request ohne Header blieb unangemeldet. Ein unbekannter Header legte jedoch automatisch ein neues Konto an und meldete es an. Außerdem blieb eine bestehende Sitzung bei anschließend fehlendem Header erhalten. Ein unmittelbar an das Backend übermittelter manipulierter Admin-Header erzeugte in dieser isolierten Simulation eine Admin-Sitzung; der Test umging Serve und beweist keinen Zugriff aus dem Tailnet. Das synthetische unbekannte Konto wurde zurückgerollt.

Die automatische Anlage unbekannter Konten widerspricht der verbindlichen Anforderung. Deshalb bleibt Remote User für Web und API deaktiviert und die getestete native Anmeldung erhalten. [Tailscale Serve](https://tailscale.com/docs/features/tailscale-serve) entfernt laut Dokumentation eingehende Identitätsheader vor dem Setzen eigener Werte; eine Ende-zu-Ende-Abnahme der automatischen Anmeldung, eindeutige Kontozuordnung, Logout, Gerätewiderruf und zweite Identität sind damit nicht erbracht. Keine selbst entwickelte Authentifizierung als Ersatz einführen.

## Historische Prüfung und mögliche spätere Änderungen

Die folgenden Prüfschritte beschreiben die frühere SSO-Untersuchung beziehungsweise Bedingungen für eine spätere bewusste Änderung. Sie sind keine V1.0-Voraussetzung. Der Betreiber bestätigte die Fernzugriffstests zu Hause und über Mobilfunk für V1.1 (Issue #10).

1. Tailnet-Grants auf zwei zugelassene Identitäten begrenzen. Getrennte normale Anwendungskonten und technisches Administratorkonto vorbereiten. Eindeutige Zuordnung des tatsächlichen Login-Headers zu den vorhandenen Konten erproben; keine unbekannten Identitäten oder zusätzlichen Rechte freigeben. Getaggte Client-Geräte liefern keinen Benutzerheader.
2. Paperless-Testinstanz ausschließlich an Loopback veröffentlichen; aus LAN und Tailnet nicht direkt erreichbar. Tailscale Serve als einziger normaler Einstieg. Erst dann Remote-User-Authentifizierung in der gewählten Paperless-Version prüfen (`PAPERLESS_ENABLE_HTTP_REMOTE_USER`, `PAPERLESS_HTTP_REMOTE_USER_HEADER_NAME`; Kandidat `HTTP_TAILSCALE_USER_LOGIN`). Header für API nicht pauschal aktivieren. Kein produktiver Einsatz vor erfolgreichen Tests.
3. Je Konto automatische Anmeldung und Objekt-/Freigaberechte mit Testdokumenten prüfen. Unbekannte/fehlende Identität, manipulierte Header, direkte Zugriffe, Gerätewiderruf, Logout/Sitzungsdauer und technische Administration prüfen.
4. Lokalen administrativen Notfallzugang ohne Tailscale mit SSH-Schlüssel, geschütztem lokalem Tunnel und separatem Administratorkonto praktisch erproben. Wiederherstellung der Kontenzuordnung, VPN-Registrierung und Zugangsdaten dokumentieren.
5. Falls Auto-Login nicht sicher oder zuverlässig unterstützt wird, private HTTPS-Verbindung und die native Anmeldung verwenden. Keine Eigenentwicklung oder zusätzliche IdP-Infrastruktur allein dafür.

Weitere Anwendungen werden erst bei Bedarf einzeln bewertet. Lokale Identitäten und Berechtigungen bleiben immer erhalten.

Quellen: [Tailscale Serve](https://tailscale.com/docs/features/tailscale-serve) · [Paperless-Konfiguration](https://docs.paperless-ngx.com/configuration/)
