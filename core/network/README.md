# Netzwerk

**Status:** Einrichtungsentwurf; lokale Tests offen.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Voraussetzungen und Installation

- Pi im bestehenden Heimnetz per Ethernet (bevorzugt) oder WLAN verbinden. DHCP-Reservierung oder konfliktfreie statische Adresse nach tatsächlichem Router und DHCP-Bereich; keine Beispiel-IP blind übernehmen.
- FRITZ!Box, Starlink und andere Router unterstützen; keine öffentlichen Anwendungsports oder UPnP-Freigaben. IPv4 und IPv6 berücksichtigen.
- Netzwerkdaten nur lokal erfassen. Nur tatsächlich benötigte Geräte und Ports für [Tailscale](../tailscale/README.md) auswählen; keine pauschale LAN-Route.
- Optionale separate Netzwerkzone erst bei Bedarf, kein Zwang zu neuer Hardware.

## Prüfung und Wiederherstellung

Adresse nach Neustart verifizieren, lokale und externe Negativtests durchführen. DNS, Adressreservierungen und ausgewählte Geräte lokal dokumentieren und beim Restore erneut prüfen. Details: [Host](../host/README.md), [Fernzugriff](../../docs/06-fernzugriff.md).
