# Einfache Fehlerüberwachung

Version 1.0 benötigt keinen separaten Monitoring-Dienst. Vorhandene System-/Docker-/Backup-Ausgaben nutzen; relevante Fehler, Backup-Alter und freier Speicher getrennt auf microSD, Daten-SSD und Backup-Medium müssen für den Administrator erkennbar sein. Temperatur und RAM in der Hardwareabnahme messen. Erst bei einem konkreten Problem einen zusätzlichen Dienst prüfen.

Ausfall eines Diensts, fehlende/falsche Daten-SSD, fehlendes/volles Backup-Medium und Neustart überprüfen. Keine Portal- oder API-Integration.
