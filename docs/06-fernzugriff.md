# Sicherer Fernzugriff mit Tailscale

> **Version 1.0:** Tailscale ist der normale Webzugang auch zu Hause, mit privatem HTTPS, getrennten Konten und restriktiven Grants. MFA ist für die Administration verbindlich, für das zweite Konto empfohlen. Benutzer und Geräte benötigen administrative Freigabe. Sicherer lokaler administrativer Notfallzugang ohne VPN; Scanner/OCR/Backup bleiben lokal funktionsfähig. Kein zusätzlicher Identitätsserver. [Gesamtarchitektur](00-plattformarchitektur.md).

## Verbindliches Ziel

Paperless Home ist für privaten Zugriff auch von außerhalb des Heimnetzes vorgesehen; der Betreiber bestätigte die Fernzugriffstests für V1.1. Tailscale läuft als Systemdienst direkt auf demselben Raspberry Pi 5 (8 GB RAM) wie Paperless-ngx, nicht in dessen Docker-Compose-Stack. Ein zweiter Server ist nicht erforderlich. Der Tailscale-Dienst ist vom Neustart der Paperless-Container unabhängig; die Anwendung selbst ist während ihres Neustarts vorübergehend nicht erreichbar. Bei einem Ausfall des Pi oder des Internetzugangs fällt auch der Fernzugriff aus.

Starlink ist ein Anwendungsbeispiel für einen Internetanschluss mit CGNAT: Bei Standard-IPv4 sind eingehende Verbindungen nicht ohne Weiteres möglich, und der Starlink-Router bietet keine Portweiterleitung. Tailscale stellt verschlüsselte Verbindungen zwischen zugelassenen Endgeräten her und kann bei Bedarf verschlüsselte Relays verwenden. Keine öffentliche IPv4-Adresse, kein DynDNS und keine Portfreigabe erforderlich. Das Konzept ist ausdrücklich nicht auf Starlink beschränkt.

Tailscale ist verbindlicher Bestandteil der Gesamtinstallation, und normaler Webzugang auch zu Hause. Bei VPN-Ausfall kann die normale Weboberfläche ausfallen; Scanner/OCR/Backup und lokaler administrativer Notfallzugang bleiben davon unabhängig. Der externe Zugang benötigt ein Tailscale-Konto und dessen Koordinationsdienst; Dokumente werden weiterhin lokal aufbewahrt, nicht in einem Cloud-Archiv. Externe Verbindungen sind verschlüsselt, können abhängig von NAT und Erreichbarkeit aber über Relays laufen.

## Unterstützte Anschlussarten (Zielkonzept)

| Heimrouter / Internetanschluss | Einrichtung |
| --- | --- |
| FRITZ!Box, z. B. DSL, Kabel oder Glasfaser | Pi im bestehenden Heimnetz betreiben; möglichst DHCP-Reservierung im Router. Kein zusätzliches FRITZ!Box-VPN erforderlich. |
| Starlink | Pi im bestehenden Heimnetz betreiben; je nach Routergeneration Ethernet oder WLAN, stabile LAN-Adresse sicherstellen. |
| Andere Heimrouter | Gleicher Installationsweg mit den entsprechenden lokalen Netzwerkeinstellungen. |

Ob der Anschluss eine öffentliche IP-Adresse, DS-Lite oder CGNAT verwendet, ändert die vorgesehene Tailscale-Installation nicht. Voraussetzung ist ein funktionierendes lokales Netz und ausgehender Internetzugang für Tailscale; restriktive Firewalls können zusätzliche ausgehende Freigaben erfordern. Es werden keine eingehenden Portfreigaben eingerichtet. Ein vorhandenes Router-VPN ist nicht Bestandteil dieser Anleitung und muss nicht ersetzt werden. Die Anschlussarten sind konzeptionell berücksichtigt, aber noch nicht praktisch validiert.

## Architektur

- Raspberry Pi OS: Tailscale-Systemdienst, lokale Netzwerkkonnektivität, SSH und Samba-Import.
- Docker Compose: Paperless, Datenbank und Broker wie bisher.
- Tailscale-Netz (Tailnet): getrennte Identitäten für die beiden Benutzer; keine geteilten Anmeldedaten.
- Private HTTPS-Adresse für Paperless (Tailscale Serve; nicht Funnel).
- Ausgewählte Heimnetzgeräte und Freigaben nur über die jeweils eingerichteten, restriktiv freigegebenen Zugangswege erreichen. Beim letzten lesenden Abgleich kündigte der Pi selbst keine Subnetzroute an. Der Betreiber bestätigt den eingerichteten Zugang beider Personen; der konkrete Weg ist noch anonymisiert zu dokumentieren.
- Zugriff auf lokale Netzlaufwerke über den VPN-Tunnel und normale SMB-/Dateifreigabeberechtigungen des jeweiligen Zielsystems. Der Scanner-Importordner, das eigentliche Archiv, Datenbank und Backup-Datenträger werden nicht als allgemeine Netzlaufwerke bereitgestellt.

## Zugriffsmodell

| Funktion | Benutzer A | Benutzer B |
| --- | --- | --- |
| Paperless über privates HTTPS | Ja, eigenes Konto | Ja, eigenes Konto |
| Eigene Dokumente / gezielte Dokumentfreigaben | Ja | Ja |
| SSH zum Pi und technische Administration | Ja, mit getrenntem Administrationszugang | Nein |
| Ausgewählte weitere Heimnetzgeräte | Ja | Ja |
| Ausgewählte Netzlaufwerke | Ja | Ja |
| Pauschaler Zugriff auf fremde Dokumente / Backups | Nein im persönlichen Konto | Nein |

Die Liste der konkreten LAN-Ziele, Dienste und Berechtigungen wird bei der Inbetriebnahme lokal festgelegt. Die Konten können unterschiedliche Geräte und Laufwerke erreichen; Zugriff wird je Konto und Ziel explizit gewährt. Tailscale-Netzwerkrechte ergänzen, ersetzen aber nicht die eigenen Berechtigungen der Dateifreigaben und Paperless-Konten. Das technische Administrationskonto bleibt wie bisher getrennt; Systemadministration kann grundsätzlich auf Systemdaten zugreifen.

## Umsetzung und Sicherheitsanforderungen

1. Nach erfolgreichem microSD-Boot Tailscale für Raspberry Pi OS anhand der offiziellen Paket-Dokumentation installieren, Systemdienst aktivieren und im privaten Tailnet registrieren. Separate Identitäten verwenden; das zweite Konto bleibt Member ohne Administrationsrechte. Der Betreiber bestätigt dessen Zugang und Gerätefreigaben. MFA ist für die Administration verpflichtend, für das zweite persönliche Konto empfohlen. Der Geräte-Schlüsselablauf soll für die drei vorgesehenen Geräte deaktiviert werden; sein tatsächlicher Stand wurde beim lesenden Abgleich nicht geprüft. Keine Anmeldedaten ins Repository.
2. Vor Freigabe von Diensten eine restriktive Tailnet-Policy mit getrennten Benutzerrollen und ziel-/portbezogenen Grants erstellen. Eine standardmäßig offene Allow-all-Policy ersetzen. Beispielregeln nur mit neutralen Platzhaltern dokumentieren; reale E-Mail-Adressen, Tailnet-Hostnamen, IP-Adressen und Schlüssel bleiben lokal.
3. Paperless über Tailscale Serve per HTTPS erreichbar machen. Paperless ausschließlich an Loopback binden; keinen zusätzlichen LAN-Bind. Die native Paperless-Anmeldung ist für V1.0 akzeptiert; automatisches SSO ist keine Voraussetzung. Lokaler administrativer Notfallzugang via SSH mit Schlüssel und Tunnel wurde praktisch geprüft. Kein Funnel, keine öffentliche Freigabe von Port 8000, SSH, SMB oder Datenbank/Broker.
4. Nur tatsächlich benötigte Ziele und Ports über restriktive Grants freigeben. Subnetzrouten nur konfigurieren, falls der konkrete Zugangsweg sie benötigt; der Pi kündigte beim letzten Abgleich keine an. Keine pauschale Weiterleitung oder Exit Node.
5. Netzlaufwerke über die VPN-Verbindung mit den jeweiligen normalen Zugangsdaten einbinden. SMB-Server auf sichere Protokolle und eigene Freigaberechte konfigurieren; keine SMB-Freigabe ins öffentliche Internet. Tailscale-Zugriff auf den Scanner-SMB-Dienst des Pi und den technischen Backup-Bereich nicht freigeben.
6. Gerätesperre, Entzug von Zugriffen, Aktualisierung des Dienstes und Wiederanmeldung nach Neuinstallation dokumentieren. Lokale Policy und Wiederherstellungshinweise mit angemessenem Schutz sichern, aber keine wiederverwendbaren Tailscale-Schlüssel im Git-Repository speichern. Bei Verlust des Pi den alten Knoten widerrufen und den neuen anmelden.

Ohne MFA steigt das Risiko einer Kontoübernahme bei entwendeten Zugangsdaten. Deaktivierter Geräte-Schlüsselablauf bedeutet, dass ein kompromittiertes oder verlorenes Gerät nicht allein durch den regulären Schlüsselablauf ausscheidet: Die Administration muss es ausdrücklich sperren oder entfernen. Freigaben und Grants ersetzen diesen Entzug nicht.

## Weitere Prüfungen und Betrieb

Der Betreiber bestätigte die Fernzugriffstests zu Hause und über Mobilfunk für V1.1 (Issue #10); sie waren keine V1.0-Voraussetzung. Die folgenden Punkte beschreiben weitere Prüfungen und Betriebsfälle; bereits dokumentierte Tests bleiben gültig.

- Beide Benutzer melden sich von außerhalb des WLANs (z. B. Mobilfunk) über ihre eigenen VPN-Konten an und erreichen Paperless über HTTPS; eigene Dokumente und gezielte Freigaben funktionieren, fremde private Dokumente sind nicht sichtbar.
- Benutzer A erreicht die Administrationsschnittstelle per SSH, Benutzer B nicht.
- Beide Benutzer erreichen die jeweils ausgewählten Heimnetzgeräte und SMB-Laufwerke mit den vorgesehenen Freigaberechten; nicht erlaubte Ziele und Ports werden blockiert. Keine allgemeine Freigabe des Subnetzes.
- Paperless, Datenbank, SMB und SSH sind nicht öffentlich über das Internet freigegeben. Keine öffentliche Funnel-Konfiguration. Negativtest von einem nicht angemeldeten Endgerät.
- VPN bleibt mit gestoppten Paperless-Containern verfügbar; nach Pi-Neustart funktionieren die freigegebenen Dienste wieder. Rekonfiguration bei System-microSD- oder SSD-Ausfall und Entzug eines Endgeräts nachvollziehbar.
- VPN-Ausfall beeinflusst den lokalen Scan-, OCR-, Archivierungs- und Backup-Betrieb nicht; geschützter administrativer Notfallzugang funktioniert ohne VPN. Normale Browser-Zugriffe zu Hause erfolgen über Tailscale.

Host und privates Paperless-HTTPS sind eingerichtet und in früheren Tests teilweise praktisch geprüft (Issues #1 und #2). Der Betreiber bestätigt den zweiten Zugang und die ausgewählten Ziele; deren konkrete Policy und Gerätedetails wurden beim letzten lesenden Abgleich nicht unabhängig eingesehen.

### V1.1: gezielte praktische Prüfung

Die folgende Tabelle bewahrt den Stand der früheren Einzelprüfungen. Anschließend bestätigte der Betreiber die Fernzugriffsprüfungen als positiv; einzelne zusätzliche Ergebnisse wurden nicht gesondert dokumentiert. Die jeweiligen Zugangsdaten geben die Personen selbst ein. Für Schreibtests nur eindeutig gekennzeichnete synthetische Dateien im eigenen Testordner verwenden und anschließend entfernen; keine bestehende Datei überschreiben. Tatsächliche Adressen, Gerätenamen, Dateien und Dokumentinhalte bleiben lokal.

| Prüfung | Persönliches Konto A | Persönliches Konto B |
| --- | --- | --- |
| Zu Hause: privates HTTPS und native Paperless-Anmeldung | Damals nicht einzeln dokumentiert | Damals nicht einzeln dokumentiert |
| Über Mobilfunk: privates HTTPS und native Paperless-Anmeldung | Vom Betreiber auf dem eigenen Handy als erfolgreich bestätigt | Damals nicht einzeln dokumentiert |
| Jeweils freigegebene Heimgeräte und persönliche Laufwerke einschließlich Austausch auf den dafür vorgesehenen Geräten | Damals am getesteten Handy laut Betreiber nicht benötigt | Damals nicht einzeln dokumentiert |
| Nicht freigegebene Ziele und administrative Zugänge auf nicht berechtigten Geräten | Damals nicht einzeln dokumentiert | Damals nicht einzeln dokumentiert |

Für jeden Netzwechsel Tailscale auf dem jeweils eigenen Gerät verbinden und die bereitgestellten privaten Ziele aufrufen. Das Mobilfunkgerät beziehungsweise der Hotspot muss tatsächlich das Heim-WLAN verlassen; nur das Abschalten einer sichtbaren WLAN-Verbindung allein beweist den verwendeten Netzweg nicht. Für die administrative SSH-Prüfung nur das dafür ausdrücklich berechtigte Gerät und Konto verwenden; der andere Zugang soll abgewiesen werden. Ein nicht erreichbares Ziel belegt für sich genommen keine bestimmte Firewall- oder Grant-Regel. Bei Abweichungen Zugangsweg und Fehlermeldung lokal prüfen; keine Freigaben zur bloßen Erleichterung des Tests erweitern.

## Quellen

- [Starlink: IP-Adressen](https://starlink.com/de/support/article/1192f3ef-2a17-31d9-261a-a59d215629f4)
- [Tailscale: Linux-Installation](https://tailscale.com/docs/install/linux)
- [Tailscale: Subnet Routing](https://tailscale.com/docs/use-cases/personal-or-at-home-use/access-devices-without-tailscale)
- [Tailscale: Grants](https://tailscale.com/docs/reference/syntax/grants)
- [Tailscale: Serve](https://tailscale.com/docs/features/tailscale-serve)
- [Tailscale: Firewall-Anforderungen](https://tailscale.com/docs/reference/faq/firewall-ports)
- [Tailscale: Verbindungstypen](https://tailscale.com/docs/reference/connection-types)
