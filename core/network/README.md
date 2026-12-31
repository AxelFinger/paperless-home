# Netzwerk

**Status:** Das Referenzsystem verwendet Ethernet mit DHCP; frühere lokale Netzwerk- und Notfallzugangstests sind dokumentiert. Der Betreiber bestätigte die Fernzugriffstests zu Hause und über Mobilfunk für V1.1.

Am Referenzgerät verwendet Ethernet IPv4 per DHCP. Beim eingesetzten Starlink-Router ist nach Betreiberangabe keine DHCP-Reservierung verfügbar; die empfangenen Lease-Daten weisen keinen zuverlässig nutzbaren Vergabebereich aus. Deshalb wurde keine statische Adresse gesetzt und keine Routerkonfiguration verändert. Ein wiederholter gleicher DHCP-Lease ist kein Nachweis dauerhafter Stabilität; diese Anforderung bleibt offen.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Voraussetzungen und Installation

- Pi im bestehenden Heimnetz per Ethernet (bevorzugt) oder WLAN verbinden. DHCP-Reservierung oder konfliktfreie statische Adresse nach tatsächlichem Router und DHCP-Bereich; keine Beispiel-IP blind übernehmen.
- FRITZ!Box, Starlink und andere Router unterstützen; keine öffentlichen Anwendungsports oder UPnP-Freigaben. IPv4 und IPv6 berücksichtigen.
- Netzwerkdaten nur lokal erfassen. Nur tatsächlich benötigte Geräte und Ports für [Tailscale](../tailscale/README.md) auswählen; keine pauschale LAN-Route.
- Optionale separate Netzwerkzone erst bei Bedarf, kein Zwang zu neuer Hardware.

Bei einer späteren statischen Adresse müssen DHCP-Bereich, konfliktfreier freier Adressraum, Präfix, Gateway und DNS nachweislich feststehen. Vor einer Änderung an NetworkManager einen zeitlich begrenzten automatischen Rückfall auf die funktionierende Verbindung einrichten und den lokalen SSH-Zugang aus einer zweiten Sitzung prüfen. Ist der DHCP-Bereich nicht zuverlässig bestimmbar, DHCP beibehalten; keine Adresse durch bloßes Anpingen als dauerhaft frei annehmen. Starlink-Geräte und ihre Funktionen unterscheiden sich; eine Reservierung nicht pauschal voraussetzen.

## Prüfung und Wiederherstellung

Adresse nach Neustart verifizieren, lokale und externe Negativtests durchführen. DNS, Adressreservierungen und ausgewählte Geräte lokal dokumentieren und beim Restore erneut prüfen. Details: [Host](../host/README.md), [Fernzugriff](../../docs/06-fernzugriff.md).
