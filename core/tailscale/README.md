# Tailscale – Fernzugriff

**Status:** Hostpaket 1.106.6 ist installiert und der Knoten online. Privates HTTPS und ausgewählte frühere Zugriffstests sind dokumentiert. Der Betreiber bestätigt den eingerichteten zweiten Zugang und die Gerätefreigaben; die Policy wurde beim letzten lesenden Abgleich nicht unabhängig eingesehen.

Beim letzten Abgleich wurden vom Pi keine Subnetzrouten angekündigt; Tailscale-SSH und die Übernahme fremder Subnetzrouten waren deaktiviert. Ohne SSD war der Knoten online. Eine neue lokale SSH-Sitzung gelang bei angehaltenem Tailscale-Dienst; anschließend wurde dieser wieder gestartet. Die Betreiberbestätigung des zweiten Zugangs ist von einer unabhängig durchgeführten Testserie zu unterscheiden. Fernzugriffstests gehören zu V1.1.

Die offene Standardpolicy wurde durch restriktive Grants ersetzt. Frühere Tests der damaligen Policy prüften SSH über IPv4, TCP-Erreichbarkeit von SSH und HTTPS über IPv6, HTTPS im Browser sowie die Sperre von Port 8000 über IPv4 und IPv6. Die lokale SSH-Administration bleibt verfügbar. Tailscale-SSH ist deaktiviert; der SSH-Test nutzt den bestehenden OpenSSH-Dienst und einen eigenen Schlüssel. Die aktuelle vollständige Policy wurde beim letzten Abgleich nicht eingesehen.

Der Betreiber bestätigt, dass die zweite persönliche Identität als reguläres Mitglied und die Gerätefreigaben eingerichtet sind und ausgewählte Dienste erreicht werden. MFA beim gewählten Anmeldeanbieter ist empfohlen, aber nicht verpflichtend. Der Geräte-Schlüsselablauf soll für die drei vorgesehenen Geräte deaktiviert werden; sein tatsächlicher Stand wurde beim letzten Abgleich nicht geprüft. Die Paperless-Anmeldung bleibt nativ. Die SSH-Regel war beim früheren Test gerätespezifisch; bei Neuregistrierung die lokal hinterlegten Selektoren und Tests prüfen. Keine tatsächlichen Konten, Adressen oder Einladungslinks in Git ablegen.

Wird das zweite Konto ohne MFA übernommen, können gestohlene Anmeldedaten leichter missbraucht werden. Ohne Geräte-Schlüsselablauf bleibt ein verlorenes oder kompromittiertes Gerät bis zum ausdrücklichen Entzug länger nutzbar. Administrative Freigaben und restriktive Grants reduzieren den erreichbaren Bereich, ersetzen aber keinen Geräteentzug.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Installation und Konfiguration

1. [Host](../host/README.md), stabiles [Netzwerk](../network/README.md) und lokaler Notfallzugang bereitstellen.
2. Tailscale direkt auf Raspberry Pi OS nach [offizieller Linux-Anleitung](https://tailscale.com/docs/install/linux) installieren, nicht im Docker-Stack. Dienst aktivieren und registrieren.
3. Zwei getrennte Identitäten einrichten; MFA für die Administration verwenden und für das zweite Konto empfehlen. Benutzer und Geräte administrativ freigeben. Den Geräte-Schlüsselablauf für die drei vorgesehenen Geräte deaktivieren. Standardmäßige Allow-all-Policy durch restriktive Grants ersetzen. Nur ausgewählte Geräte und Ports je Benutzer freigeben, SSH nur Admin-Gerät.
4. Paperless per [Tailscale Serve](../reverse-proxy/README.md) privat über HTTPS und mit nativer Paperless-Anmeldung bereitstellen. Automatisches SSO ist keine V1.0-Voraussetzung. Kein Funnel/kein Exit Node im Startprofil. Subnetzrouten nur für konkret benötigte Ziele und mit expliziten Grants; keine öffentliche Portweiterleitung.

## Abnahme/Restore

Fernzugriffstests zu Hause und über Mobilfunk gehören zu V1.1 (Issue #10). Scanner- und Alltagstests laufen im Betrieb. Frühere Notfallzugangs- und Neustarttests sind dokumentiert. Policy und tatsächlich verwendete Zugangswege geschützt dokumentieren, alte Knoten bei Neuinstallation widerrufen und neu registrieren. Keine VPN-Schlüssel in Git.

[Vollständiges Fernzugriffskonzept](../../docs/06-fernzugriff.md) · [Issue #1](https://github.com/AxelFinger/paperless-home/issues/1).
