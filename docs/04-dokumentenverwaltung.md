# Dokumente und Benutzer

> **Einordnung:** Dieses Dokument beschreibt das Paperless-Fachmodul. Das übergeordnete Zielkonzept und die verpflichtenden SSO-/Sicherheitsanforderungen stehen in der [Gesamtarchitektur](00-plattformarchitektur.md).

Zwei persönliche Paperless-Konten für Benutzer A (`benutzer-a`) und Benutzer B (`benutzer-b`). Beide sind normale Benutzer und erhalten die erforderlichen Modellrechte für Dokumente, Tags, Absender, Dokumententypen sowie Upload. Für Wartung gibt es ein separates technisches Administratorkonto (nur bei Bedarf nutzen; Superuser können fremde Dokumente sehen).

## Importregeln

In der Administration zwei Workflows mit Trigger „Verarbeitung gestartet“ (Consumption Started) konfigurieren. Quelle: Importordner. Filter: Dateipfad des jeweiligen Unterordners (z. B. Glob `*/benutzer-a/*` bzw. `*/benutzer-b/*`, anhand der tatsächlichen Pfade testen). Aktion: Eigentümer auf das jeweilige Konto setzen, Tag Posteingang vergeben. Keine pauschalen Dokumentenfreigaben. Unzugeordnete Eingänge durch das Administratorkonto kontrollieren; bei Uploads den jeweiligen Eigentümer prüfen.

Steuerunterlagen, Kontoauszüge und sonstige persönliche Dokumente werden strikt dem jeweiligen Eigentümer zugeordnet. Gemeinsame Dokumente werden nur in Ausnahmefällen über Objektberechtigungen gezielt an das andere Konto freigegeben. Keine automatische gemeinsame Freigabe. Die beiden Scannerprofile sind eine Zuordnungshilfe, keine Authentifizierung am Scanner.

## Schlanker Start

- Typen: Rechnung, Vertrag, Bescheid, Kontoauszug, Gehaltsabrechnung, sonstiger Schriftverkehr.
- Tags: Posteingang, Steuern, Finanzen, Immobilie, Versicherungen, Beruf, Gesundheit, Steuerrelevant.
- Absender bei tatsächlichem Bedarf anlegen, nicht vorab eine vollständige Taxonomie bauen.
- Neue Dokumente prüfen, insbesondere Eigentümer, Datum, Typ und OCR. Danach Posteingang entfernen.

## Initiale Klassifizierung

Die Struktur entsteht aus einem umfangreichen, vielfältigen, zunächst eingescannten Dokumentenbestand eines Pilotkontos. Kein vorhandener digitaler Bestand wird vorausgesetzt. Das zweite Konto liefert keine Dokumente für die initiale Analyse. Technische Tests erfolgen vorher ausschließlich mit synthetischen Testdokumenten; echte Pilotdaten erst nach erfolgreichem Berechtigungs- und Backup-/Restore-Grundtest.

1. Repräsentativen Stapel aus verschiedenen Dokumentenarten, Lebensbereichen, Absendern und Jahren einscannen. Umfang nach Bestand bestimmen; nicht auf eine kleine Stichprobe begrenzen.
2. Aus dem Pilotbestand gemeinsam Dokumententypen, Absender, Benennungsregeln und Tags ableiten. Datum, Typ, Absender und Tags nicht redundant modellieren. Nur sinnvolle Kategorien anlegen.
3. Klassifizierungsvorschläge gemeinsam prüfen und freigeben. Erst anschließend die freigegebene Struktur und Zuordnung über die Paperless-Oberfläche oder REST-API einrichten. Keine ungeprüfte automatische Massenänderung. Produktive Daten, Auswertungen und konkrete private Konfiguration ausschließlich lokal halten.
4. Paperless mit den geprüften Zuordnungen trainieren. Weitere, nicht zur Strukturentwicklung verwendete Dokumente als unabhängigen Testsatz zurückhalten.
5. Bewährte allgemeine Taxonomie für das zweite Konto verfügbar machen, ohne Dokumente oder private Metadaten freizugeben. Rechte für Kategorien/Typen und persönliche Absender gesondert prüfen. Beide Konten erhalten dieselbe Funktionalität.

Die konkrete Analyse- und Freigabeumgebung wird nach Erhalt des Scanners gemeinsam festgelegt. Eine anfängliche KI-gestützte Analyse ist möglich, aber keine direkte Cloud-Übertragung echter Dokumente ohne ausdrückliche Freigabe. Kein Export persönlicher Inhalte in Git.

## Quality Gate im laufenden Betrieb

Zweistufig, zunächst ohne externe KI:

1. Paperless importiert, führt OCR aus und klassifiziert anhand seiner Regeln und seines lokalen Klassifikators.
2. Ein lokales, regelbasiertes Quality Gate prüft den resultierenden Dokumententitel, Typ, Absender, Tags, Datum, OCR-Qualität, mögliche Duplikate und Konsistenz. Unvollständige oder widersprüchliche Ergebnisse bleiben zur Bearbeitung im Posteingang; keine automatische Löschung. Regeln und erwartete Ergebnisse werden aus der Initialisierung abgeleitet und mit synthetischen Fällen getestet.

Die Eigentümerzuordnung und Rechte ergeben sich ausschließlich aus dem Eingangspfad bzw. authentifizierten Upload, niemals aus Klassifikation oder KI. Unzugeordnete Eingänge dürfen normalen Benutzern nicht pauschal angezeigt werden; vor Produktivbetrieb einen solchen Fall explizit testen. Ein gemeinsamer Dienst darf keine Ergebnisse eines Kontos dem anderen offenlegen.

Ein eigener Dienst oder eine Codex-/LLM-Anbindung im laufenden Betrieb ist kein Bestandteil des ersten Ausbaus. Zuerst prüfen, wie weit Paperless-Workflows und einfache lokale Regeln reichen. Der Mechanismus für Prüfstatus und ggf. ergänzende API-Prüfung wird erst nach dem Praxistest konkretisiert.

Vorgeschlagene Qualitätsziele für den unabhängigen Testsatz: 100 % korrekte Eigentümerzuordnung, keine unberechtigten Zugriffe, mindestens 95 % korrekt erkannte Dokumententypen und Absender sowie 90 % sinnvolle Tags und aussagekräftige Titel. Definition der Messung und Grenzwerte gemeinsam bei der Initialisierung präzisieren; keine zugesicherte Erkennungsleistung.

## Abnahmetest

Je Konto ein Testdokument über Scanner und Web hochladen. Abmelden, mit dem zweiten Konto anmelden und Suche, Dokumentenliste, direkte Dokument-URL und Download überprüfen. Privatdokument darf nicht zugänglich sein. Ein freigegebenes Dokument muss dagegen erreichbar sein. Test auch für einen Import ohne passende Regel. Vor Übernahme echter Pilotunterlagen zusätzlich die Backup-/Restore-Grundabnahme abschließen. Papierkorb auf 90 Tage konfigurieren und Selbstwiederherstellung je Konto sowie Zugriffstrennung prüfen.

Quellen: [Paperless-ngx Usage](https://docs.paperless-ngx.com/usage/), [REST API](https://docs.paperless-ngx.com/api/).
