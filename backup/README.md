# Plattform-Backup und Restore

**Status:** Bestehendes Paperless-Zielkonzept, gemeinsame Implementierung noch offen. [Gesamtarchitektur](../docs/00-plattformarchitektur.md).

## Einrichtung

1. Erst SSD-Boot prüfen. microSD ausschließlich als lokales Backup-Ziel, nicht bootfähig; Kapazität feststellen, vor Formatierung Inhalte prüfen (Formatierung löscht diese), UUID/Mountpoint eindeutig festlegen. Kein Fallback auf System-SSD.
2. Restic bevorzugt prüfen: [offizielle Anleitung](https://restic.readthedocs.io/en/stable/). Verschlüsselung, unabhängige Recovery-Schlüssel, deduplizierte versionierte Snapshots, Fehler-/Kapazitätschecks. Eine räumlich getrennte, nicht dauerhaft vom Produktivserver beschreibbare Kopie vorsehen; Medium und Intervalle offen.
3. Pro Modul konsistente Export-/Datenbankadapter, Konfiguration, Versionsstand und Restore-Reihenfolge definieren. Paperless-Export inkrementell beibehalten. Keine Snapshots nur wegen flüchtiger Daten; Änderungen und Löschungen berücksichtigen.
4. Bei Bedarf, vor Updates und nach definierten modulspezifischen Intervallen sichern; keine produktive Nutzung ohne Grundrestore, kein automatisches Löschen des letzten gültigen Stands.

## Abnahme

Fehlendes/falsches/full Backup-Medium, unterbrochene Sicherung, Wiederherstellung einzelner Objekte und vollständiger Neuaufbau einschließlich Identitätsdienst prüfen. [Paperless-Sicherung](../docs/05-backup-und-restore.md) · [Issue #4](https://github.com/AxelFinger/paperless-home/issues/4). Die frühen Paperless-Skripte liegen unter [modules/paperless/scripts](../modules/paperless/scripts) und sind nicht freigegeben.
