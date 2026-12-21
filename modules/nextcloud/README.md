# Nextcloud – Dateien, Kalender, Kontakte und Fotos

**Status:** Geplantes Modul; konkrete Compose-Konfiguration und Version stehen aus.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Voraussetzungen

[Pflichtkern](../../core/README.md), SSO/ZFA, privates HTTPS und [Backup](../../backup/README.md). Freier Speicher und Ressourcen auf dem Pi prüfen. Paperless und Jellyfin sind keine Voraussetzungen.

## Installation (nach Integrationsprüfung)

1. ARM64-kompatible Nextcloud-Version, Datenbank und Cache auswählen; eigenes Compose-Projekt, persistente Volumes, Secrets lokal und keine öffentlichen Backend-Ports. [Offizielle Installation](https://docs.nextcloud.com/server/stable/admin_manual/installation/).
2. Private HTTPS-Adresse, zentrale Anwendungsidentitäten, Rollen und SSO konfigurieren; keine getrennten Alltagspasswörter. Native Clients und notwendige widerrufbare App-Zugangsdaten prüfen.
3. Files, Calendar, Contacts und Fotoverwaltung einrichten. Persönliche und gemeinsame Ordner, Kalender/Adressbücher mit expliziten Rechten.
4. [Android mit DAVx5](https://docs.nextcloud.com/server/stable/user_manual/en/groupware/sync_android.html), [iOS mit CalDAV/CardDAV](https://docs.nextcloud.com/server/stable/user_manual/en/groupware/sync_ios.html) und Desktop-Dateisynchronisierung konfigurieren. Standardkonten, Foto-Upload und Offline-Abgleich testen.
5. Migration über geprüfte Exporte/Importe; keine ursprünglichen Daten vor verifiziertem Sync und Backup löschen.

## Betrieb, Tests und Restore

Dateien/Versionen, Datenbank, Konfiguration, Kalender/Kontakte und Rechte konsistent sichern und isoliert restaurieren; Sync-Konflikte, Löschungen, Benutzertrennung, Gerätewiderruf und VPN-Ausfall testen. Vor Update sichern; bei Deinstallation Daten behalten. Konkrete Befehle und Versionen in [Issue #6](https://github.com/AxelFinger/paperless-home/issues/6) nachtragen.
