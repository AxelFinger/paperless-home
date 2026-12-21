# Tailscale – Fernzugriff

**Status:** Verbindlicher Hostdienst, noch nicht auf dem Pi getestet.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Installation und Konfiguration

1. [Host](../host/README.md), stabiles [Netzwerk](../network/README.md) und lokaler Notfallzugang bereitstellen.
2. Tailscale direkt auf Raspberry Pi OS nach [offizieller Linux-Anleitung](https://tailscale.com/docs/install/linux) installieren, nicht im Docker-Stack. Dienst aktivieren und registrieren.
3. Zwei getrennte Identitäten mit MFA/Passkey einrichten; standardmäßige Allow-all-Policy durch restriktive Grants ersetzen. Nur ausgewählte Geräte und Ports je Benutzer freigeben, SSH nur Admin-Gerät.
4. Private HTTPS-Bereitstellung mit [HTTPS-Einstieg](../reverse-proxy/README.md) koordinieren. Kein Funnel/kein Exit Node im Startprofil. Subnet Routing nur für genehmigte Ziele und mit expliziten Grants; keine öffentliche Portweiterleitung.

## Abnahme/Restore

Mobilfunkzugriff je Konto, unberechtigte Ziele, Geräteentzug, lokale Nutzung ohne VPN, Containerstop und Neustart prüfen. Policy/Routen geschützt dokumentieren, alte Knoten bei Neuinstallation widerrufen und neu registrieren. Keine VPN-Schlüssel in Git.

[Vollständiges Fernzugriffskonzept](../../docs/06-fernzugriff.md) · [Issue #1](https://github.com/AxelFinger/paperless-home/issues/1).
