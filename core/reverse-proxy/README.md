# Privater HTTPS-Einstieg

**Status:** Konzept; Produkt, Routing und TLS-Integration noch offen.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Voraussetzungen

[Docker](../docker/README.md), [Tailscale](../tailscale/README.md), [Sicherheit](../security/README.md), [SSO/ZFA](../identity/README.md). Kein öffentliches ACME-/HTTP-Portforwarding als Voraussetzung.

## Einrichtung (noch zu konkretisieren)

- Tailscale Serve und bei Bedarf einen schlanken Reverse Proxy für private HTTPS-Zugänge und lokale HTTPS-Nutzung bewerten. Zertifikate, DNS, Service-URLs und lokale Erreichbarkeit ohne VPN-Koordination prüfen.
- Interne Backends nicht allgemein veröffentlichen; Header aus untrusted Clients entfernen, vertrauenswürdige Proxy-Kette, CSRF/Redirects, WebSockets und Uploads prüfen. Keine Authentifizierung nur durch das Portal.
- Pro Modul Ziel, Zugriffsschutz, TLS, Client-Unterstützung und Backup der Konfiguration dokumentieren; tatsächliche Compose-Datei erst nach Auswahl einchecken.

## Abnahme

HTTPS und Zertifikatsprüfung, direkte Backend-Aufrufe, lokale Nutzung, Mobilfunk, SSO-Weiterleitung, manipulierte Header, Uploads und Medienwiedergabe testen. Konfiguration und Schlüssel geschützt sichern; keine personenbezogenen Domains oder Secrets in Git.
