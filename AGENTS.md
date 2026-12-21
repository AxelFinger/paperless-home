# Projektregeln

- Das Repository dokumentiert eine allgemeingültige, reproduzierbare Installation. Verwende neutrale Beispiele wie `benutzer-a` und `benutzer-b`.
- Keine persönlichen Benutzernamen, privaten Verhältnisse, lokalen Pfade, produktiven Dokumente, Zugangsdaten, Datenbanken, Sicherungen oder personenbezogenen Screenshots in Dateien, Commit-Nachrichten, Issues oder Pull Requests aufnehmen.
- Persönliche Konfiguration ausschließlich lokal halten. Die Git-Autorenzuordnung zum Projektinhaber ist ausdrücklich erwünscht.
- Änderungen vor jedem Commit auch auf unbeabsichtigte private Angaben prüfen. Keine echten Dokumente für Tests oder Beispiele verwenden.
- Das Repository bleibt bis zur erfolgreichen Prüfung der aktuellen Dateien und der historischen Git-Referenzen privat (Issue #5).

## Architekturregeln

- Verbindliches Zielkonzept: `docs/00-plattformarchitektur.md`. Pflichtkern vor produktiven Fachmodulen; SSO und ZFA sind nicht optional.
- Bewährte Open-Source-Komponenten integrieren; keine eigenen Kryptografie-, Authentifizierungs- oder Synchronisierungsverfahren. Module unabhängig halten, offene Standards und messbare Abnahmekriterien verwenden.
- Keine öffentliche Dienstfreigabe; keine neue Netzwerkhardware als Voraussetzung des Basisprofils. Tailscale, Host-/Docker-Firewall und selektive Zugriffe testen.
- Backup/Restore und Rechte mit synthetischen Testdaten praktisch abnehmen, bevor echte Daten aufgenommen werden. Bestehende Entwürfe nicht als getestete Installation darstellen.

- Jede Kernkomponente und jedes Fachmodul besitzt eine eigene README mit Voraussetzungen, Installationsschritten, lokaler Konfiguration, Betrieb/Updates, Backup/Restore und Abnahme. Ungeklärte Produktentscheidungen und nicht getestete Befehle klar kennzeichnen. Keine leeren Platzhalterverzeichnisse.
