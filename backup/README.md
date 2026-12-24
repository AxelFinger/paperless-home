# Backup und Restore

Version 1.0 sichert nur Paperless und die für seinen Wiederaufbau nötige lokale Konfiguration. Der verbindliche Ablauf, Aufbewahrung, Fehlerfälle, unabhängige Kopie und Abnahme stehen in [Backup und Wiederherstellung](../docs/05-backup-und-restore.md) (Issue #4).

Restic und der vorhandene Paperless-Exporter sind für lokale verschlüsselte Sicherungen eingerichtet. Ein Vollrestore und Einzelimporte wurden mit synthetischen Dokumenten isoliert geprüft; unabhängige Kopie, vollständiger Host-Neuaufbau und weitere Abnahmen bleiben offen. Die drei allgemeinen Netzlaufwerke sind nicht Teil der Sicherung. Kein produktiver Import vor abgeschlossener Rechte-, Backup- und Restore-Grundabnahme.
