# Backup und Restore

Version 1.0 beschreibt das vorhandene lokale Backup von Paperless und ausgewählter Konfiguration. Ablauf, Aufbewahrung, Fehlerfälle und Grenzen stehen in [Backup und Wiederherstellung](../docs/05-backup-und-restore.md) (Issue #4).

Restic und der vorhandene Paperless-Exporter sind für lokale verschlüsselte Sicherungen eingerichtet. Ein Vollrestore und Einzelimporte wurden mit synthetischen Dokumenten isoliert geprüft. Eine unabhängige Kopie, die Sicherung der drei allgemeinen Netzlaufwerke, ein vollständiger Host-Neuaufbau und ein gesonderter Backup-Nachweis für KI-Ergebnisse sind keine V1.0-Voraussetzungen; die entsprechenden Daten beziehungsweise Nachweise fehlen weiterhin. Das lokale Backup und die allgemeinen Netzlaufwerke liegen auf demselben physischen Laufwerk.
