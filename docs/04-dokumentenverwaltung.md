# Dokumente und Benutzer

> **Einordnung:** Dieses Dokument beschreibt das Paperless-Fachmodul. Das übergeordnete Zielkonzept und die verbindlichen Anmelde- und Sicherheitsanforderungen stehen in der [Gesamtarchitektur](00-plattformarchitektur.md).

Zwei persönliche Paperless-Konten für Benutzer A (`benutzer-a`) und Benutzer B (`benutzer-b`); tatsächliche Kontonamen bleiben lokal. Beide sind normale Benutzer mit persönlich gesetzten Passwörtern. Für Wartung gibt es ein separates technisches Administratorkonto (nur bei Bedarf nutzen; Superuser können fremde Dokumente sehen).

## Importregeln

In der Administration zwei Workflows mit Trigger „Verarbeitung gestartet“ (Consumption Started) konfigurieren. Quelle: Importordner. Filter: Dateipfad des jeweiligen Unterordners. Aktion: Eigentümer auf das jeweilige Konto setzen. Der native Tag `Posteingang` ist als Posteingangstag eingerichtet und für beide normalen Konten sichtbar; Paperless weist ihn neuen Dokumenten automatisch zu. Ein synthetischer Ordnerimport und ein synthetischer Web-Upload der beiden Konten bestätigten Tag und Eigentümerzuordnung ohne Fremdfreigabe. Keine pauschalen Dokumentenfreigaben. Unzugeordnete Eingänge durch das Administratorkonto kontrollieren; bei Uploads den jeweiligen Eigentümer prüfen.

Zwei administrative Auffangregeln weisen Ordnerimporte zunächst dem technischen Administratorkonto zu. Zwei native Profilregeln überschreiben diese Zuordnung für die jeweiligen Eingangsordner. Die Regeln und ihre Reihenfolge wurden mit synthetischen Dateien getestet und ihr aktiver Zustand erneut lesend geprüft; ein eigentümerloses Dokument wäre für normale Benutzer mit allgemeinem Leserecht sichtbar. Der Betreiber berichtet, dass der begrenzte Pilotbetrieb mit echten Dokumenten des ersten Kontos läuft; das unabhängige Review bleibt offen.

## Wiederherstellung der Importregeln

Die Zuordnung der realen lokalen Konten zu den Beispielen `benutzer-a` und `benutzer-b` ist ausschließlich lokal festzuhalten. Die Regeln werden im administrativen Paperless-Bereich als native Workflows eingerichtet:

| Reihenfolge | Auslöser | Quelle und Pfadfilter | Aktion |
| --- | --- | --- | --- |
| 0 | Verarbeitung gestartet | Importordner, kein Pfadfilter | Eigentümer: technisches Administratorkonto |
| 1 | Verarbeitung gestartet | Importordner, kein Pfadfilter | Eigentümer: technisches Administratorkonto; unabhängige Ersatzregel |
| 10 | Verarbeitung gestartet | Importordner, `/usr/src/paperless/consume/benutzer-a/*` | Eigentümer: Konto A |
| 20 | Verarbeitung gestartet | Importordner, `/usr/src/paperless/consume/benutzer-b/*` | Eigentümer: Konto B |

Alle Regeln müssen aktiv sein. Die Pfade beziehen sich auf die Containeransicht; die Profilordner auf der SSD müssen den Bind-Mounts entsprechen. Paperless arbeitet die Regeln in aufsteigender Reihenfolge ab, sodass eine passende Profilregel die administrative Vorgabe überschreibt. In isolierten Simulationen führten fehlende oder deaktivierte Profilregeln zur administrativen Auffangzuordnung. Ein unerwarteter Pfad und ein unter fremdem Oberordner liegender ähnlich benannter Profilpfad fielen ebenfalls auf die Administration zurück. Die zweite Auffangregel verwendet einen eigenen Trigger und eine eigene Aktion; mit jeweils einer deaktivierten Auffangregel blieb die administrative Zuordnung in der Simulation erhalten. **Grenze:** Sind beide Auffangregeln gleichzeitig unwirksam und greift keine Profilregel, kann ein Eingang eigentümerlos und für normale Konten sichtbar werden. Beide Regeln vor Änderungen, nach Wiederherstellung und Updates kontrollieren; das ist keine technische Garantie gegen gleichzeitige Fehlkonfiguration.

Bei einer Wiederherstellung zunächst getrennte normale Konten und das technische Konto wiederherstellen, dann die vier Workflows mit den tatsächlichen lokalen Konten, den nativen Posteingangstag und die nachstehende Berechtigungsmatrix kontrollieren oder neu anlegen. Einzelne Dokumentfreigaben sind gesonderte Objektberechtigungen und müssen nach Restore überprüft werden. Ein isolierter Vollrestore mit synthetischen Daten einschließlich Workflows, Benutzern und getesteten Rechten wurde vor der jüngsten Metadatenrechte-Änderung durchgeführt; Einzelheiten und Grenzen stehen in [Backup und Restore](05-backup-und-restore.md). Vor Wiederaufnahme von Importen Testdaten für beide Profile, unbekannte Pfade, deaktivierte Regeln, Rechte und Eigentümer erneut prüfen; keine Produktions-Volumes überschreiben.

## Persönliche Metadaten und Berechtigungen

| Funktion | Reguläres Konto A / B | Technische Administration |
| --- | --- | --- |
| Eigene Tags, Korrespondenten, Dokumenttypen und gespeicherte Ansichten | Anzeigen, anlegen, bearbeiten und löschen; Zuordnungsregeln der eigenen Metadaten bearbeiten | Verwalten |
| Private Metadaten des anderen Kontos | Kein Zugriff ohne ausdrückliche Freigabe | Verwalten |
| Gemeinsame, gezielt lesend freigegebene Metadaten | Verwenden, ohne eigene Änderungs- oder Löschfreigabe nicht bearbeiten | Anlegen und gezielt freigeben |
| Benutzer-, Gruppen- und Aufgabenlisten; globale Workflows und Systemkonfiguration | Keine zusätzlichen allgemeinen Lese- oder Administrationsrechte | Bestehende administrative Rechte |
| Dokumente | Bestehende Dokumentrechte und Eigentümerzuordnung unverändert | Bestehende administrative Rechte |

Die vier Metadatentypen erhalten für beide normalen Konten die jeweiligen nativen Modellrechte `view`, `add`, `change` und `delete`; Objektzugriff bleibt über Eigentümer und gesonderte Freigaben begrenzt. Neue Objekte erhalten bei normalem Anlegen ohne explizite Eigentümerangabe das erstellende Konto und sind zunächst privat. Gemeinsame Metadaten gezielt durch die Administration einem Eigentümer zuordnen und für beide lesend freigeben, statt sie eigentümerlos anzulegen. In dieser Paperless-Version sind eigentümerlose Metadaten mit den entsprechenden Modellrechten allgemein bearbeitbar. Der zuvor eigentümerlose Posteingangstag gehört deshalb jetzt der technischen Administration; beide Konten haben eine explizite Lesefreigabe, aber keine Änderungs- oder Löschfreigabe. Sein Kennzeichen als Posteingangstag bleibt erhalten.

Bei einem Wiederaufbau die Modellrechte für beide Konten vergeben und den Posteingangstag mit administrativem Eigentümer und zwei Lesefreigaben wiederherstellen; vor der Wiederaufnahme laufender Importe die Freigaben und die automatische Posteingangszuweisung kontrollieren. Die Rechteerweiterung, das Anlegen, Ändern und Löschen eigener Metadaten sowie das Lesen gemeinsamer und die Sperre privater fremder Objekte wurden mit synthetischen Objekten in zurückgerollten Transaktionen geprüft. Die native API validierte für beide Konten die manuelle Zuordnung gemeinsamer Metadaten zu einem ungespeicherten synthetischen Dokument; das Speichern wurde dabei nicht getestet. Die Schutzwirkung für den gemeinsamen Posteingang wurde gesondert synthetisch und nach der Änderung lesend geprüft. Keine echten Dokumente wurden für die Tests abgerufen oder geändert.

### Automatische Zuordnung und Grenzen

Beide Konten konnten in einem zurückgerollten synthetischen Test die Zuordnungsregeln ihrer eigenen Tags, Korrespondenten und Dokumenttypen über die native API bearbeiten. Die native Zuordnung prüft für Dokumente mit Eigentümer die für dieses Konto sichtbaren Tags, Korrespondenten und Dokumenttypen. Isolierte synthetische Regeln bestätigten, dass private Metadaten des anderen Kontos nicht zugeordnet werden und freigegebene gemeinsame Metadaten berücksichtigt werden. Fehlt der Dokumenteneigentümer, durchsucht die native Zuordnung dagegen Metadaten beider Konten. Der gleichzeitige Ausfall beider administrativen Auffangregeln bleibt deshalb auch für die Klassifizierung relevant. Diese Tests prüften die Zuordnungsfunktionen isoliert, nicht die gesamte Importkette mit neuen Regeln.

Der native automatische Klassifikator verwendet laut geprüftem Quellcode ein gemeinsames Trainingsmodell für Dokumente außerhalb des Posteingangs; eine getrennte Trainingsbasis je Eigentümer ist damit nicht nachgewiesen. Seine Ergebniszuordnung wird für Dokumente mit Eigentümer auf sichtbare Metadaten eingeschränkt. Manuelle Korrekturen können künftig zum Training beitragen; die konkrete Qualität und das Zusammenspiel bei echten Dokumenten sind noch offen. Keine globalen Klassifizierungsregeln wurden für diese Änderung aktiviert. Automatisches Entfernen des Posteingangstags ist noch nicht eingerichtet. Persönliche und gemeinsame Kategorien entstehen erst bei tatsächlichem Bedarf; es wurde keine Struktur vorweggenommen.

Eine gezielte Einzelfreigabe wurde durch die technische Administration an synthetischen Dokumenten getestet und anschließend entfernt. Administrative Einzelfreigaben sind vorläufig akzeptiert. Als spätere Lösung sind die Gruppe „Gemeinsam“ und native Paperless-Workflows vorgesehen; deren Einrichtung und sichere Wirkung sind noch nicht abgenommen. Selbstständiges Freigeben durch normale Konten ist noch nicht abgenommen: Das dafür untersuchte allgemeine Benutzer-Leserecht würde auch Metadaten anderer Benutzer offenlegen und wurde nicht vergeben. Das allgemeine Leserecht für Verarbeitungsaufgaben wurde ebenfalls nicht vergeben, da ein synthetischer Test Dateinamen fremder Ordnerimporte sichtbar machte; dadurch können Statusabfragen in der Oberfläche mit HTTP 403 scheitern.

Steuerunterlagen, Kontoauszüge und sonstige persönliche Dokumente werden strikt dem jeweiligen Eigentümer zugeordnet. Gemeinsame Dokumente werden nur in Ausnahmefällen über Objektberechtigungen gezielt an das andere Konto freigegeben. Keine automatische gemeinsame Freigabe. Die beiden Scannerprofile sind eine Zuordnungshilfe, keine Authentifizierung am Scanner.

## Schlanker Start

Der Betreiber berichtet, dass der begrenzte Pilot läuft. Dafür nur das erste persönliche Konto verwenden, keine automatische gemeinsame Freigabe einrichten, sämtliche Papieroriginale behalten und nach größeren Scan-Sitzungen zusätzlich ein manuelles Backup auslösen. Keine Übertragung echter Dokumente an externe KI-Dienste oder externe Speicher. Die zweite Tailscale-Identität und ihre Zugriffstests, SSO, eine unabhängige Sicherungskopie und der vollständige Host-Neuaufbau bleiben zurückgestellt. Das unabhängige Review ist weiterhin offen.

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

Die konkrete Analyse- und Freigabeumgebung wird gemeinsam festgelegt. Im begrenzten Pilotbetrieb werden keine echten Dokumente an externe KI-Dienste oder externe Speicher übertragen. Kein Export persönlicher Inhalte in Git.

## Klassifizierung und Qualitätskontrolle im laufenden Betrieb

Paperless importiert, führt OCR aus und nutzt vorhandene Workflows und Klassifizierung. Neue oder unklare Dokumente verbleiben im Posteingang zur manuellen Kontrolle; keine automatische Löschung. Erst konkrete wiederkehrende Fehlklassifikationen erfassen, dann vorhandene Regeln verbessern. Eine eigene automatische Prüfsoftware oder zusätzliche KI ist für Version 1.0 nicht vorgesehen.

Die Eigentümerzuordnung und Rechte ergeben sich ausschließlich aus dem Eingangspfad bzw. authentifizierten Upload, niemals aus Klassifikation oder KI. Unzugeordnete Eingänge dürfen normalen Benutzern nicht pauschal angezeigt werden. Beide Konten und Freigaben mit synthetischen Testfällen prüfen.

100 % korrekte Eigentümerzuordnung in den Abnahmetests und keine unberechtigten Zugriffe sind verbindlich. Klassifizierungsqualität anhand eines unabhängigen Testsatzes beobachten; keine unbelegten Prozentwerte als Produktivfreigabe voraussetzen.

## Abnahmetest

Je Konto ein Testdokument über Scanner und Web hochladen. Abmelden, mit dem zweiten Konto anmelden und Suche, Dokumentenliste, direkte Dokument-URL und Download überprüfen. Privatdokument darf nicht zugänglich sein. Ein freigegebenes Dokument muss dagegen erreichbar sein. Test auch für einen Import ohne passende Regel. Vor Übernahme echter Pilotunterlagen zusätzlich die Backup-/Restore-Grundabnahme abschließen. Papierkorb auf 90 Tage konfigurieren und Selbstwiederherstellung je Konto sowie Zugriffstrennung prüfen.

Quellen: [Paperless-ngx Usage](https://docs.paperless-ngx.com/usage/), [REST API](https://docs.paperless-ngx.com/api/).
