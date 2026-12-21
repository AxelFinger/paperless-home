# Privater HTTPS-Einstieg

**Status:** Tailscale Serve als Vorzugslösung, Integration noch nicht getestet.

- Paperless-Backend nur an Loopback binden und via Serve privat über HTTPS erreichbar machen. Keine öffentliche Freigabe (Funnel), kein direkter LAN-/Tailnet-Backend-Port.
- URL/CSRF, Proxy-Header, Uploads und Zertifikatsprüfung anhand der installierten Version testen. Erlaubte Benutzer durch Grants einschränken.
- Browser im Alltag auch zu Hause über Tailscale; lokaler SSH-Notfallzugang separat. Kein zusätzlicher Proxy oder eigener Zertifikatsdienst ohne konkreten Bedarf.
- Authentifizierungsheader nur von Serve akzeptieren, [Anmeldeprüfung](../identity/README.md) durchführen.

[Offizielle Serve-Dokumentation](https://tailscale.com/docs/features/tailscale-serve)
