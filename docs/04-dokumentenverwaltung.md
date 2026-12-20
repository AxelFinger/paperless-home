# Dokumente und Benutzer

Zwei persönliche Paperless-Konten für Benutzer A (`benutzer-a`) und Benutzer B (`benutzer-b`). Beide sind normale Benutzer und erhalten die erforderlichen Modellrechte für Dokumente, Tags, Absender, Dokumententypen sowie Upload. Für Wartung gibt es ein separates technisches Administratorkonto (nur bei Bedarf nutzen; Superuser können fremde Dokumente sehen).

## Importregeln

In der Administration zwei Workflows mit Trigger „Verarbeitung gestartet“ (Consumption Started) konfigurieren. Quelle: Importordner. Filter: Dateipfad des jeweiligen Unterordners (z. B. Glob `*/benutzer-a/*` bzw. `*/benutzer-b/*`, anhand der tatsächlichen Pfade testen). Aktion: Eigentümer auf das jeweilige Konto setzen, Tag Posteingang vergeben. Keine pauschalen Dokumentenfreigaben. Unzugeordnete Eingänge durch das Administratorkonto kontrollieren; bei Uploads den jeweiligen Eigentümer prüfen.

Steuerunterlagen, Kontoauszüge und sonstige persönliche Dokumente werden strikt dem jeweiligen Eigentümer zugeordnet. Gemeinsame Dokumente werden nur in Ausnahmefällen über Objektberechtigungen gezielt an das andere Konto freigegeben. Keine automatische gemeinsame Freigabe. Die beiden Scannerprofile sind eine Zuordnungshilfe, keine Authentifizierung am Scanner.

## Schlanker Start

- Typen: Rechnung, Vertrag, Bescheid, Kontoauszug, Gehaltsabrechnung, sonstiger Schriftverkehr.
- Tags: Posteingang, Steuern, Finanzen, Immobilie, Versicherungen, Beruf, Gesundheit, Steuerrelevant.
- Absender bei tatsächlichem Bedarf anlegen, nicht vorab eine vollständige Taxonomie bauen.
- Neue Dokumente prüfen, insbesondere Eigentümer, Datum, Typ und OCR. Danach Posteingang entfernen.

## Abnahmetest

Je Konto ein Testdokument über Scanner und Web hochladen. Abmelden, mit dem zweiten Konto anmelden und Suche, Dokumentenliste, direkte Dokument-URL und Download überprüfen. Privatdokument darf nicht zugänglich sein. Ein freigegebenes Dokument muss dagegen erreichbar sein. Test auch für einen Import ohne passende Regel. Erst danach echte Unterlagen übernehmen.

Quelle: [Paperless-ngx Usage](https://docs.paperless-ngx.com/usage/).
