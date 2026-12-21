# Installationsprofile

**Status:** Zielkonzept, noch keine ausführbaren Profile.

- Basis: Pflichtkern einschließlich SSO/ZFA, private HTTPS-Zugänge, Backup und Monitoring.
- Referenzhaushalt: Basis + Paperless, Nextcloud, Jellyfin und Portal.
- Individuell: beliebige Fachmodule zusätzlich zur Basis; keine zusätzlichen Fachmodulabhängigkeiten erzwingen.
- Erweiterte Härtung: optional getrennte Netzwerkzone/externe Firewall. Keine Voraussetzung für die Basis.

Profile enthalten keine individuellen Netzadressen, Konten oder Secrets. Abhängigkeiten validieren; keine Daten bei Modulabbau löschen.
