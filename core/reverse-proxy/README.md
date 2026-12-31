# Privater HTTPS-Einstieg

**Status:** Tailscale Serve mit Paperless über privates HTTPS und ausschließlich Loopback-Backend praktisch geprüft. Funnel wurde nicht aktiviert. Die HTTPS-Aktivierung erfolgte nach ausdrücklicher Freigabe der dauerhaften Veröffentlichung des Geräte- und Tailnet-DNS-Namens in Zertifikatstransparenz-Logs.

HTTPS und native Administratoranmeldung funktionierten vom berechtigten Laptop. Port 8000 war über LAN sowie Tailnet-IPv4 und -IPv6 nicht direkt erreichbar. Bei gestopptem Tailscale gelang über einen lokalen SSH-Tunnel die Anmeldung mit einem temporären technischen Testadministratorkonto und ein authentifizierter API-Abruf; das Testkonto wurde entfernt. Synthetische Upload- und CSRF-Tests beider Paperless-Konten sind dokumentiert. Der Betreiber bestätigt den eingerichteten zweiten Tailscale-Zugang; der Betreiber bestätigte die Fernzugriffstests für V1.1.

- Paperless-Backend nur an Loopback binden und via Serve privat über HTTPS erreichbar machen. Keine öffentliche Freigabe (Funnel), kein direkter LAN-/Tailnet-Backend-Port.
- URL/CSRF, Proxy-Header, Uploads und Zertifikatsprüfung anhand der installierten Version testen. Erlaubte Benutzer durch Grants einschränken.
- Browser im Alltag auch zu Hause über Tailscale; lokaler SSH-Notfallzugang separat. Kein zusätzlicher Proxy oder eigener Zertifikatsdienst ohne konkreten Bedarf.
- Authentifizierungsheader nur von Serve akzeptieren, [Anmeldeprüfung](../identity/README.md) durchführen.

[Offizielle Serve-Dokumentation](https://tailscale.com/docs/features/tailscale-serve)
