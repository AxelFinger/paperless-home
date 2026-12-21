# Jellyfin – Medienserver

**Status:** Geplantes Modul; Compose, Client-/SSO-Integration noch offen.

Verbindliches Zielkonzept: [Gesamtarchitektur](../../docs/00-plattformarchitektur.md).

## Voraussetzungen

[Pflichtkern](../../core/README.md), private HTTPS-Adresse, SSO/ZFA und [Backup](../../backup/README.md), ausreichende Medienkapazität. Keine anderen Fachmodule erforderlich.

## Installation (nach Kompatibilitätsprüfung)

1. ARM64-fähige Version nach [Jellyfin-Container-Dokumentation](https://jellyfin.org/docs/general/installation/container/) wählen. Separates Compose-Netz, persistente Konfiguration/Cache, Medien möglichst read-only einbinden.
2. Private Adresse, getrennte Benutzerprofile und SSO über unterstützte Integration konfigurieren; keine öffentliche Portfreigabe.
3. Bibliotheken für Filme, Serien und Musik anlegen. PC-, Smartphone- und TV-Clients testen. Direktwiedergabe bevorzugen; Pi 5 nicht als leistungsfähigen Transcoder einplanen.
4. Codec-/Bandbreiten-/SSO-Clienttests, parallele OCR-/Cloud-Last und Temperatur prüfen.

## Betrieb/Restore

Bibliothekskonfiguration, Benutzerrechte und Wiedergabefortschritt sichern; Sicherungsumfang großer Originalmedien separat festlegen. Restore und Dateimounts testen, Updates erst nach Backup; Deinstallation ohne Datenverlust. Konkrete Befehle und Versionen: [Issue #9](https://github.com/AxelFinger/paperless-home/issues/9).
