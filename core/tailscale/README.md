# Tailscale – Fernzugriff

**Status:** Hostpaket 1.106.6 am 23.12.2026 installiert und im vorgesehenen Tailnet angemeldet; Knoten online, keine gemeldeten Gesundheitsprobleme. Zugriff und Policies nicht abgenommen.

Bei der Prüfung wurden keine Subnetzrouten angekündigt; Tailscale-SSH und die Übernahme fremder Subnetzrouten waren deaktiviert. Ohne SSD war der Knoten online. Eine neue lokale SSH-Sitzung gelang bei angehaltenem Tailscale-Dienst; anschließend wurde dieser wieder gestartet. Getrennte Identitäten, MFA, Grants, Geräteentzug und Zugriff von beiden Konten bleiben praktisch zu prüfen.

Die Administrationskonsole zeigte zunächst nur das Servergerät und ein Tailnet-Konto; die Standardpolicy erlaubte alle Verbindungen. Nach ausdrücklicher Freigabe wurde sie durch eine **Übergangspolicy** ersetzt: zunächst nur HTTPS zum Server für das bestehende Konto, kein SSH über Tailscale und keine anderen Verbindungen. Lokales SSH bleibt verfügbar. Die in der Policy hinterlegten Tests für erlaubten HTTPS-Zugriff sowie gesperrte Ports 22 und 80 wurden beim Speichern akzeptiert; das sind Policy-Tests, keine praktischen Verbindungsprüfungen. Das Administratorgerät und das zweite Konto müssen registriert, die endgültigen Zugriffsregeln für beide Benutzer und die Administrationsquelle eingerichtet und praktisch positiv wie negativ getestet werden. Keine tatsächlichen Konten, Adressen oder Einladungslinks in Git ablegen.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Installation und Konfiguration

1. [Host](../host/README.md), stabiles [Netzwerk](../network/README.md) und lokaler Notfallzugang bereitstellen.
2. Tailscale direkt auf Raspberry Pi OS nach [offizieller Linux-Anleitung](https://tailscale.com/docs/install/linux) installieren, nicht im Docker-Stack. Dienst aktivieren und registrieren.
3. Zwei getrennte Identitäten mit MFA/Passkey einrichten; standardmäßige Allow-all-Policy durch restriktive Grants ersetzen. Nur ausgewählte Geräte und Ports je Benutzer freigeben, SSH nur Admin-Gerät.
4. Paperless per [Tailscale Serve](../reverse-proxy/README.md) privat über HTTPS und bevorzugt automatische Anmeldung mit geprüften Identitätsheadern bereitstellen. Kein Funnel/kein Exit Node im Startprofil. Subnet Routing nur für genehmigte Ziele und mit expliziten Grants; keine öffentliche Portweiterleitung.

## Abnahme/Restore

Mobilfunkzugriff je Konto, unberechtigte Ziele, Geräteentzug, normalen Zugriff zu Hause über Tailscale, lokalen Admin-Notfallzugang und Scanner/OCR/Backup ohne VPN, Containerstop und Neustart prüfen. Policy/Routen geschützt dokumentieren, alte Knoten bei Neuinstallation widerrufen und neu registrieren. Keine VPN-Schlüssel in Git.

[Vollständiges Fernzugriffskonzept](../../docs/06-fernzugriff.md) · [Issue #1](https://github.com/AxelFinger/paperless-home/issues/1).
