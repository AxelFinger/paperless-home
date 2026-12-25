# Tailscale – Fernzugriff

**Status:** Hostpaket 1.106.6 am 23.12.2026 installiert und im vorgesehenen Tailnet angemeldet; Knoten online, keine gemeldeten Gesundheitsprobleme. Zugriff und Policies nicht abgenommen.

Bei der Prüfung wurden keine Subnetzrouten angekündigt; Tailscale-SSH und die Übernahme fremder Subnetzrouten waren deaktiviert. Ohne SSD war der Knoten online. Eine neue lokale SSH-Sitzung gelang bei angehaltenem Tailscale-Dienst; anschließend wurde dieser wieder gestartet. Zweite Identität, administrative Gerätefreigabe, Schlüsselablauf, Grants, Geräteentzug und Zugriff von beiden Konten bleiben praktisch zu prüfen.

Die offene Standardpolicy wurde ersetzt. Aktuell erlaubt die Übergangspolicy dem vorhandenen Konto HTTPS zum Server und ausschließlich dem registrierten Administrationslaptop SSH zum Server, jeweils über IPv4 und IPv6. Die Policy enthält Positiv- und Negativtests. Praktisch wurden SSH über IPv4, TCP-Erreichbarkeit von SSH und HTTPS über IPv6, HTTPS im Browser sowie die Sperre von Port 8000 über IPv4 und IPv6 geprüft. Die lokale SSH-Administration bleibt verfügbar. Tailscale-SSH ist deaktiviert; der SSH-Test nutzt den bestehenden OpenSSH-Dienst und einen eigenen Schlüssel.

Für die zweite Person wurde eine neue einmalige Einladung mit der Rolle Member ohne Administrationsrechte erstellt; die Annahme benötigt administrative Benutzerfreigabe. MFA beim gewählten Anmeldeanbieter ist empfohlen, aber nicht verpflichtend. Die Gerätefreigabe ist ebenfalls verbindlich. Der Geräte-Schlüsselablauf soll für die drei vorgesehenen Geräte deaktiviert werden; weder dessen Umsetzung noch die Gerätefreigabe wurden bei dieser Dokumentationsänderung geprüft. Die bestehende restriktive Policy bleibt erhalten. Nach persönlicher Anmeldung und administrativer Freigabe die konkrete Identität auf den Server und ausschließlich TCP 443 beschränken; positive HTTPS- sowie negative SSH- und Backend-Tests für IPv4 und IPv6 ergänzen. Über HTTPS sollen Paperless und die Samba-Passwortseite erreichbar sein; die Paperless-Anmeldung bleibt nativ. Bis zur Freigabe und zu den praktischen Tests bleibt dieser Zugang offen. Die aktuelle Regel für SSH ist gerätespezifisch; bei Neuregistrierung des Administrationslaptops oder Servers müssen die lokal hinterlegten Geräteselektoren und Tests überprüft werden. Keine tatsächlichen Konten, Adressen oder Einladungslinks in Git ablegen.

Wird das zweite Konto ohne MFA übernommen, können gestohlene Anmeldedaten leichter missbraucht werden. Ohne Geräte-Schlüsselablauf bleibt ein verlorenes oder kompromittiertes Gerät bis zum ausdrücklichen Entzug länger nutzbar. Administrative Freigaben und restriktive Grants reduzieren den erreichbaren Bereich, ersetzen aber keinen Geräteentzug.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Installation und Konfiguration

1. [Host](../host/README.md), stabiles [Netzwerk](../network/README.md) und lokaler Notfallzugang bereitstellen.
2. Tailscale direkt auf Raspberry Pi OS nach [offizieller Linux-Anleitung](https://tailscale.com/docs/install/linux) installieren, nicht im Docker-Stack. Dienst aktivieren und registrieren.
3. Zwei getrennte Identitäten einrichten; MFA für die Administration verwenden und für das zweite Konto empfehlen. Benutzer und Geräte administrativ freigeben. Den Geräte-Schlüsselablauf für die drei vorgesehenen Geräte deaktivieren. Standardmäßige Allow-all-Policy durch restriktive Grants ersetzen. Nur ausgewählte Geräte und Ports je Benutzer freigeben, SSH nur Admin-Gerät.
4. Paperless per [Tailscale Serve](../reverse-proxy/README.md) privat über HTTPS und bevorzugt automatische Anmeldung mit geprüften Identitätsheadern bereitstellen. Kein Funnel/kein Exit Node im Startprofil. Subnet Routing nur für genehmigte Ziele und mit expliziten Grants; keine öffentliche Portweiterleitung.

## Abnahme/Restore

Mobilfunkzugriff je Konto, unberechtigte Ziele, Geräteentzug, normalen Zugriff zu Hause über Tailscale, lokalen Admin-Notfallzugang und Scanner/OCR/Backup ohne VPN, Containerstop und Neustart prüfen. Policy/Routen geschützt dokumentieren, alte Knoten bei Neuinstallation widerrufen und neu registrieren. Keine VPN-Schlüssel in Git.

[Vollständiges Fernzugriffskonzept](../../docs/06-fernzugriff.md) · [Issue #1](https://github.com/AxelFinger/paperless-home/issues/1).
