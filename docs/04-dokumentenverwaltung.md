# Dokumente und Benutzer

> **Einordnung:** Dieses Dokument beschreibt das Paperless-Fachmodul. Das übergeordnete Zielkonzept und die verbindlichen Anmelde- und Sicherheitsanforderungen stehen in der [Gesamtarchitektur](00-plattformarchitektur.md).

Zwei persönliche Paperless-Konten für Benutzer A (`benutzer-a`) und Benutzer B (`benutzer-b`); tatsächliche Kontonamen bleiben lokal. Beide sind normale Benutzer mit persönlich gesetzten Passwörtern. Für Wartung gibt es ein separates technisches Administratorkonto (nur bei Bedarf nutzen; Superuser können fremde Dokumente sehen).

## Importregeln

In der Administration zwei Workflows mit Trigger „Verarbeitung gestartet“ (Consumption Started) konfigurieren. Quelle: Importordner. Filter: Dateipfad des jeweiligen Unterordners. Aktion: Eigentümer auf das jeweilige Konto setzen. Der native Tag `Posteingang` ist als Posteingangstag eingerichtet und für beide normalen Konten sichtbar; Paperless weist ihn neuen Dokumenten automatisch zu. Ein synthetischer Ordnerimport und ein synthetischer Web-Upload der beiden Konten bestätigten Tag und Eigentümerzuordnung ohne Fremdfreigabe. Keine pauschalen Dokumentenfreigaben. Unzugeordnete Eingänge durch das Administratorkonto kontrollieren; bei Uploads den jeweiligen Eigentümer prüfen.

Zwei administrative Auffangregeln weisen Ordnerimporte zunächst dem technischen Administratorkonto zu. Zwei native Profilregeln überschreiben diese Zuordnung für die jeweiligen Eingangsordner. Die Regeln und ihre Reihenfolge wurden mit synthetischen Dateien getestet und ihr aktiver Zustand erneut lesend geprüft; ein eigentümerloses Dokument wäre für normale Benutzer mit allgemeinem Leserecht sichtbar. Der Betreiber berichtet, dass der begrenzte Pilotbetrieb mit echten Dokumenten des ersten Kontos läuft; das unabhängige V1.0-Abschlussreview hat er durchgeführt.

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
| Benutzerliste | Lesen; keine Benutzer anlegen, ändern oder löschen | Verwalten |
| Gruppenliste | Lesen; keine Gruppen anlegen, ändern oder löschen | Verwalten |
| Aufgabenliste | Eigene und nicht zugeordnete Aufgaben lesen und quittieren | Verwalten |
| Globale Workflows und Systemkonfiguration | Keine zusätzlichen allgemeinen Lese- oder Administrationsrechte | Bestehende administrative Rechte |
| Persönliche Oberflächeneinstellungen | Eigene Einstellungen lesen und speichern | Verwalten |
| Dokumente | Bestehende Dokumentrechte und Eigentümerzuordnung unverändert | Bestehende administrative Rechte |

Die vier Metadatentypen erhalten für beide normalen Konten die jeweiligen nativen Modellrechte `view`, `add`, `change` und `delete`; Objektzugriff bleibt über Eigentümer und gesonderte Freigaben begrenzt. Für das Speichern eigener Oberflächeneinstellungen benötigen sie zusätzlich `documents.add_uisettings`; die native Schnittstelle speichert dabei für das angemeldete Konto. Nach ausdrücklicher Entscheidung des Betreibers besitzen beide außerdem `auth.view_user` und `auth.view_group`: Die Benutzerliste enthält neben Anmeldenamen auch vorhandene Profilangaben, Gruppen, Rechte, Status und MFA-Status anderer Konten; die Gruppenliste enthält Gruppennamen und ihre Rechte. Daraus folgen keine Benutzer- oder Gruppenänderungsrechte und keine Dokumentfreigaben. Der native Freigabedialog ruft beide Listen für die Auswahl von Personen und Gruppen ab. Neue Objekte erhalten bei normalem Anlegen ohne explizite Eigentümerangabe das erstellende Konto und sind zunächst privat. Gemeinsame Metadaten gezielt durch die Administration einem Eigentümer zuordnen und für beide lesend freigeben, statt sie eigentümerlos anzulegen. In dieser Paperless-Version sind eigentümerlose Metadaten mit den entsprechenden Modellrechten allgemein bearbeitbar. Der zuvor eigentümerlose Posteingangstag gehört deshalb jetzt der technischen Administration; beide Konten haben eine explizite Lesefreigabe, aber keine Änderungs- oder Löschfreigabe. Sein Kennzeichen als Posteingangstag bleibt erhalten.

Bei einem Wiederaufbau die Modellrechte für beide Konten vergeben und den Posteingangstag mit administrativem Eigentümer und zwei Lesefreigaben wiederherstellen; vor der Wiederaufnahme laufender Importe die Freigaben und die automatische Posteingangszuweisung kontrollieren. Die Rechteerweiterung, das Anlegen, Ändern und Löschen eigener Metadaten sowie das Lesen gemeinsamer und die Sperre privater fremder Objekte wurden mit synthetischen Objekten in zurückgerollten Transaktionen geprüft. Die native API validierte für beide Konten die manuelle Zuordnung gemeinsamer Metadaten zu einem ungespeicherten synthetischen Dokument; das Speichern wurde dabei nicht getestet. Die Schutzwirkung für den gemeinsamen Posteingang wurde gesondert synthetisch und nach der Änderung lesend geprüft. Keine echten Dokumente wurden für die Tests abgerufen oder geändert.

### Automatische Zuordnung und Grenzen

Beide Konten konnten in einem zurückgerollten synthetischen Test die Zuordnungsregeln ihrer eigenen Tags, Korrespondenten und Dokumenttypen über die native API bearbeiten. Die native Zuordnung prüft für Dokumente mit Eigentümer die für dieses Konto sichtbaren Tags, Korrespondenten und Dokumenttypen. Isolierte synthetische Regeln bestätigten, dass private Metadaten des anderen Kontos nicht zugeordnet werden und freigegebene gemeinsame Metadaten berücksichtigt werden. Fehlt der Dokumenteneigentümer, durchsucht die native Zuordnung dagegen Metadaten beider Konten. Der gleichzeitige Ausfall beider administrativen Auffangregeln bleibt deshalb auch für die Klassifizierung relevant. Diese Tests prüften die Zuordnungsfunktionen isoliert, nicht die gesamte Importkette mit neuen Regeln.

Der native automatische Klassifikator verwendet laut geprüftem Quellcode ein gemeinsames Trainingsmodell für Dokumente außerhalb des Posteingangs; eine getrennte Trainingsbasis je Eigentümer ist damit nicht nachgewiesen. Seine Ergebniszuordnung wird für Dokumente mit Eigentümer auf sichtbare Metadaten eingeschränkt. Manuelle Korrekturen können künftig zum Training beitragen; die konkrete Qualität und das Zusammenspiel bei echten Dokumenten sind noch offen. Keine globalen Klassifizierungsregeln wurden für diese Änderung aktiviert. Eine native automatische Abarbeitung des Posteingangs ist nicht eingerichtet; der vorhandene KI-Pilot entfernt den Posteingangstag erst nach einer bestätigten erfolgreichen Übernahme. Seine Fertigstellung gehört zu V1.1. Persönliche und gemeinsame Kategorien werden bei tatsächlichem Bedarf ergänzt.

Eine gezielte Einzelfreigabe wurde durch die technische Administration an synthetischen Dokumenten getestet und anschließend entfernt. Administrative Einzelfreigaben sind vorläufig akzeptiert. Als spätere Lösung sind die Gruppe „Gemeinsam“ und native Paperless-Workflows vorgesehen; deren Einrichtung und sichere Wirkung sind noch nicht abgenommen. Das allgemeine Benutzer-Leserecht wurde inzwischen nach ausdrücklicher Zustimmung erteilt; selbstständiges Freigeben durch normale Konten ist damit noch nicht praktisch abgenommen. Ebenfalls nach ausdrücklicher Zustimmung besitzen beide Konten `documents.view_paperlesstask` und `documents.change_paperlesstask`. Paperless 3.6.2 zeigt ihnen damit eigene und nicht zugeordnete Aufgaben; letztere können Dateinamen von Scanner- oder Systemvorgängen enthalten und von beiden quittiert werden. Aufgaben des jeweils anderen Eigentümers bleiben gefiltert und können nicht quittiert werden. Das manuelle Starten administrativer Aufgaben blieb gesperrt. Dies wurde mit zurückgerollten synthetischen Aufgaben geprüft.

Nach der Rechteänderung wurden für beide Konten persönliche Einstellungen sowie das Anlegen, Ändern und Löschen synthetischer Ansichten, Tags, Dokumenttypen und Korrespondenten über die native API in zurückgerollten Transaktionen geprüft. Zusätzlich wurde je Konto in einer echten Browsersitzung eine synthetische Ansicht über die API erstellt und wieder gelöscht. Fremde private Testobjekte, das Ändern des jeweils anderen Benutzerkontos sowie Änderungen an einer synthetischen Testgruppe blieben gesperrt. Die Benutzer-, Gruppen- und Aufgabenliste und das Lesen persönlicher Einstellungen lieferten für beide Konten auch in den Browsersitzungen HTTP 200. Ein privates Dokument des ersten Kontos war für das zweite nicht erreichbar; für die umgekehrte Richtung stand bei der Prüfung kein geeignetes eigenes Dokument zur Verfügung. Bestehende Dokumente und Objektfreigaben wurden nicht geändert.

Steuerunterlagen, Kontoauszüge und sonstige persönliche Dokumente werden strikt dem jeweiligen Eigentümer zugeordnet. Gemeinsame Dokumente werden nur in Ausnahmefällen über Objektberechtigungen gezielt an das andere Konto freigegeben. Keine automatische gemeinsame Freigabe. Die beiden Scannerprofile sind eine Zuordnungshilfe, keine Authentifizierung am Scanner.

## Schlanker Start

Der Betreiber berichtet, dass das System im Alltag genutzt wird und der zweite persönliche Tailscale- und Paperless-Zugang sowie ausgewählte Ziele eingerichtet sind. Eine erneute unabhängige Policyprüfung fand beim letzten Abgleich nicht statt. Keine automatische gemeinsame Dokumentfreigabe einrichten; nach größeren Scan-Sitzungen zusätzlich ein manuelles Backup auslösen. Keine Übertragung echter Dokumente an externe KI-Dienste oder externe Speicher. SSO, eine unabhängige Sicherungskopie, die Sicherung allgemeiner Netzlaufwerke und der vollständige Host-Neuaufbau sind keine V1.0-Voraussetzungen. Fernzugriffstests gehören zu V1.1; Scanner- und Alltagstests laufen im Betrieb. Der Betreiber hat das unabhängige V1.0-Abschlussreview durchgeführt.

- Typen: Rechnung, Vertrag, Bescheid, Kontoauszug, Gehaltsabrechnung, sonstiger Schriftverkehr.
- Tags: Posteingang, Steuern, Finanzen, Immobilie, Versicherungen, Beruf, Gesundheit, Steuerrelevant.
- Absender bei tatsächlichem Bedarf anlegen, nicht vorab eine vollständige Taxonomie bauen.
- Neue Dokumente prüfen, insbesondere Eigentümer, Datum, Typ und OCR. Danach Posteingang entfernen.

## Initiale Klassifizierung

Die folgenden Schritte beschreiben die frühere Vorgehensweise und sind keine erneut auszuführende V1.0-Checkliste. Laut Betreiber sind Erstanalyse und einmalige Übernahme inzwischen erfolgt; spätere Korrekturen bleiben Aufgabe der jeweiligen Benutzer.

Die Struktur entsteht aus einem umfangreichen, vielfältigen, zunächst eingescannten Dokumentenbestand eines Pilotkontos. Kein vorhandener digitaler Bestand wird vorausgesetzt. Das zweite Konto liefert keine Dokumente für die initiale Analyse. Technische Tests erfolgen vorher ausschließlich mit synthetischen Testdokumenten; echte Pilotdaten erst nach erfolgreichem Berechtigungs- und Backup-/Restore-Grundtest.

1. Repräsentativen Stapel aus verschiedenen Dokumentenarten, Lebensbereichen, Absendern und Jahren einscannen. Umfang nach Bestand bestimmen; nicht auf eine kleine Stichprobe begrenzen.
2. Aus dem Pilotbestand gemeinsam Dokumententypen, Absender, Benennungsregeln und Tags ableiten. Datum, Typ, Absender und Tags nicht redundant modellieren. Nur sinnvolle Kategorien anlegen.
3. Klassifizierungsvorschläge gemeinsam prüfen und freigeben. Erst anschließend die freigegebene Struktur und Zuordnung über die Paperless-Oberfläche oder REST-API einrichten. Keine ungeprüfte automatische Massenänderung. Produktive Daten, Auswertungen und konkrete private Konfiguration ausschließlich lokal halten.
4. Paperless mit den geprüften Zuordnungen trainieren. Weitere, nicht zur Strukturentwicklung verwendete Dokumente als unabhängigen Testsatz zurückhalten.
5. Bewährte allgemeine Taxonomie für das zweite Konto verfügbar machen, ohne Dokumente oder private Metadaten freizugeben. Rechte für Kategorien/Typen und persönliche Absender gesondert prüfen. Beide Konten erhalten dieselbe Funktionalität.

Die frühere Erstanalyse und eine einmalige Übernahme sind laut Betreiber erfolgt. Die vorhandene KI-Weboberfläche ist ein Pilot; Folgeanalyse und Import werden in V1.1 fertiggestellt. Keine echten Dokumente an externe KI-Dienste oder externe Speicher übertragen. Kein Export persönlicher Inhalte in Git.

## Klassifizierung und Qualitätskontrolle im laufenden Betrieb

Paperless importiert, führt OCR aus und nutzt vorhandene Workflows und Klassifizierung. Neue oder unklare Dokumente verbleiben im Posteingang zur manuellen Kontrolle; keine automatische Löschung. Erst konkrete wiederkehrende Fehlklassifikationen erfassen, dann vorhandene Regeln verbessern. Eine eigene automatische Prüfsoftware oder zusätzliche KI ist für Version 1.0 nicht vorgesehen.

### Vorschlag zur gemeinsamen Bewertung

- **Gemeinsame Tags:** den bestehenden Posteingang und die drei nachstehenden Original-Tags verwenden. Ein späteres `Steuerrelevant` kann mehrere Dokumenttypen übergreifend kennzeichnen; nur aufnehmen, wenn der konkrete Bedarf bestätigt wird. Datum, Dokumenttyp und Korrespondent nicht als zusätzliche Tags wiederholen.
- **Persönliche Tags:** bei tatsächlichem Bedarf ein privates `Handlungsbedarf` für noch zu erledigende Vorgänge oder ein privates Projekttag verwenden. `Posteingang` bedeutet dagegen zunächst ungeprüfter Eingang. Keine personenbezogenen Namen in der gemeinsamen Struktur.
- **Dokumenttypen:** zunächst Rechnung, Bescheid, Vertrag, Abrechnung und Nachweis als Kandidaten prüfen; für unklare Schreiben eine bewusst allgemein gehaltene Kategorie nur nach Bedarf ergänzen. Ein Dokument erhält nur den zutreffenden Typ, wenn die Auswahl eindeutig ist.
- **Korrespondenten:** wiederkehrende Absender lokal prüfen und Schreibweisen vereinheitlichen. Die lokale Vorschau enthält nur unbestätigte Kopfzeilen-Kandidaten; häufige Überschriften, Adressen oder Empfängernamen sind nicht automatisch Absender. Gemeinsame Korrespondenten nur nach ausdrücklicher Freigabe mit administrativem Eigentümer und gezielten Leserechten anlegen.
- **Titel:** `JJJJ-MM-TT – Korrespondent – Dokumenttyp – kurze Unterscheidung` als Vorschlag; Datum und Absender am Dokument prüfen, keine vertraulichen Kennungen unnötig in Titel aufnehmen. Fehlende oder mehrdeutige Angaben nicht erraten.
- **Automatisierung:** stabile, präzise native Zuordnungsregeln zunächst für klar erkennbare Einzelfälle vorschlagen und vor Aktivierung anhand unabhängiger Beispiele beider Eigentümer prüfen. Den nativen lernfähigen Klassifikator erst nach ausreichender manueller Korrektur und Bewertung seiner Grenzen einsetzen. Mehrdeutiges bleibt im Posteingang; dessen automatische Abarbeitung ist noch nicht eingerichtet. Keine automatische Dokumentfreigabe und keine externe KI-Verarbeitung.

### Anonymisierte Erstanalyse

Am 25.12.2026 wurden nach Abschluss der laufenden Verarbeitung und einem erfolgreichen regulären Backup 323 Dokumente des ersten Kontos lokal und lesend ausgewertet. Zum Prüfzeitpunkt waren keine Aufgaben wartend oder gestartet. Zwei ältere fehlgeschlagene Importaufgaben bleiben ungeklärt; 16 widerrufene Aufgaben betrafen den Mail-Abruf. Daraus allein lässt sich nicht feststellen, ob alle ursprünglich beabsichtigten Dokumente erfolgreich importiert wurden. Für alle 323 vorhandenen Dokumente lag OCR-Text mit mindestens 100 Zeichen vor. Einfache Prüfungen auf sehr wenig Text, sehr geringen Buchstabenanteil und Ersatzzeichen meldeten keine Auffälligkeit; das ist keine Prüfung der inhaltlichen OCR-Richtigkeit oder Vollständigkeit.

Die lokale, nicht trainierte Schlüsselwortvorschau prüfte grobe Textmuster zu Rechnung, Bescheid, Vertrag, Abrechnung und Nachweis. Sie fand bei 112 Dokumenten genau ein solches Muster, bei 77 keines und bei 134 mehrere. Das entspricht rund 35 % eindeutigen *Mustertreffern*, nicht einer nachgewiesenen Klassifizierungsgenauigkeit; auch ein Einzelmuster kann sich auf einen Nebenvorgang beziehen. 25 gespeicherte Dokumentdaten lagen außerhalb des erwarteten Zeitraums; ob das jeweils richtig ist, wurde nicht geprüft. Seitenstruktur: 53 einseitige, 188 zwei- bis fünfseitige und 82 längere Dokumente. Es waren keine Korrespondenten oder Dokumenttypen zugewiesen. Die Auswertung fand 39 wiederkehrende Kopfzeilenmuster und lieferte für 216 Dokumente einen unbestätigten Kopfzeilen-Kandidaten; dies sind ausdrücklich keine verifizierten Absender. Kein Dokument und keine Metadaten wurden verändert.

Eine vertrauliche Einzelvorschau mit lokal erkannten Hinweisen und Titelvorschlägen liegt ausschließlich lokal außerhalb des Repositorys. Die Häufigkeiten sind eine Momentaufnahme. Vor einer tatsächlichen Klassifizierung Korrespondenten, Dokumentdaten, Typvorschläge, unklare Fälle und die älteren Fehler manuell prüfen; die Vorschau oder ihre vertraulichen Inhalte nicht an externe Dienste übertragen. Die hier verwendeten Schlüsselwortmuster sind keine aktivierten Paperless-Regeln.

Die Eigentümerzuordnung und Rechte ergeben sich ausschließlich aus dem Eingangspfad bzw. authentifizierten Upload, niemals aus Klassifikation oder KI. Unzugeordnete Eingänge dürfen normalen Benutzern nicht pauschal angezeigt werden. Beide Konten und Freigaben mit synthetischen Testfällen prüfen.

100 % korrekte Eigentümerzuordnung in den Abnahmetests und keine unberechtigten Zugriffe sind verbindlich. Klassifizierungsqualität anhand eines unabhängigen Testsatzes beobachten; keine unbelegten Prozentwerte als Produktivfreigabe voraussetzen.

## Vorschlag: Papieroriginale

Für die gemeinsame Struktur sind die drei Tags **Original aufbewahren**, **Original prüfen** und **Original entbehrlich** eingerichtet. Standard bei Unsicherheit ist **Original prüfen**. Ein Tag ist keine Rechtsauskunft und keine Freigabe zur Vernichtung. Insbesondere darf keine automatische Regel **Original entbehrlich** vergeben oder eine Entsorgung auslösen. Vor einer späteren Einzelentscheidung Vollständigkeit, Lesbarkeit, Sicherungsrisiko sowie den konkreten Aufbewahrungs- und Beweisbedarf prüfen; eine unabhängige Kopie ist derzeit nicht eingerichtet und keine V1.0-Voraussetzung.

| Unterlagen | Konservativer Vorschlag | Einordnung |
| --- | --- | --- |
| Personenstandsurkunden, Zeugnisse, notariell beurkundete oder eigenhändig unterschriebene wichtige Urkunden, gerichtliche Titel | Original aufbewahren | Praktisch wichtig und gegebenenfalls erhöhter Beweiswert; nicht pauschal als gesetzliche Pflicht zur Aufbewahrung jedes Originals darstellen. Für öffentliche und unterschriebene private Urkunden gelten besondere Beweisregeln ([§ 415 ZPO](https://www.gesetze-im-internet.de/zpo/__415.html), [§ 416 ZPO](https://www.gesetze-im-internet.de/zpo/__416.html)); die [Verbraucherzentrale](https://www.verbraucherzentrale.de/wissen/digitale-welt/datenschutz/aufbewahrungspflichten-welche-unterlagen-muss-ich-wie-lange-behalten-84296) empfiehlt, wichtige Urkunden und Zeugnisse dauerhaft aufzubewahren. |
| Renten-, Beschäftigungs- und Sozialversicherungsnachweise | Original prüfen; wichtige und schwer ersetzbare Nachweise aufbewahren | Die [Deutsche Rentenversicherung](https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Meldungen/2022/221212_aufbewahrungsfristen_beachten.html) empfiehlt, Unterlagen bis zur Klärung und Bestätigung des Rentenanspruchs aufzubewahren. Das begründet nicht pauschal eine Originalpflicht für jeden Beleg. |
| Rechnungen über steuerpflichtige grundstücksbezogene Leistungen an Privatpersonen | Original prüfen | Für die betroffenen Fälle bestehen zwei Jahre Aufbewahrungspflicht für Rechnung, Zahlungsbeleg oder andere beweiskräftige Unterlage; Beginn grundsätzlich mit Schluss des Ausstellungsjahres ([§ 14b Abs. 1 UStG](https://www.gesetze-im-internet.de/ustg_1980/__14b.html), [§ 14 Abs. 2 UStG](https://www.gesetze-im-internet.de/ustg_1980/__14.html)). Ob ein Scan genügt und welche weiteren Fristen gelten, ist im Einzelfall zu prüfen. |
| Steuer-, Vertrags-, Versicherungs-, Kauf- und sonstige Nachweise | Original prüfen | Laufzeit, offene Verfahren, Gewährleistung und Beweisbedarf einzeln bewerten. Die regelmäßige zivilrechtliche Verjährung beträgt grundsätzlich drei Jahre, ihr Beginn und Ausnahmen sind gesondert geregelt ([§§ 195, 199 BGB](https://www.gesetze-im-internet.de/bgb/__195.html)). Eine Verjährungsfrist ist keine allgemeine Aufbewahrungs- oder Vernichtungsfrist. |
| Eindeutig ersetzbare Routinekopien ohne laufenden Rechts- oder Nachweisbedarf | Original prüfen; **Original entbehrlich** nur nach ausdrücklicher manueller Einzelprüfung | Keine pauschale gesetzliche Entbehrlichkeit unterstellen. Qualität des Scans, Fristen, Originalcharakter und unabhängige Sicherung vor jeder Entscheidung prüfen. |

Zusätzliche steuerliche Aufbewahrungspflichten können unter besonderen Voraussetzungen gelten, etwa nach [§ 147a AO](https://www.gesetze-im-internet.de/ao_1977/__147a.html); die jeweils geltende Fassung und Übergangsregeln beachten. Für unklare Sachverhalte gegebenenfalls fachlichen Rat einholen.

## Abnahmetest

Je Konto ein Testdokument über Scanner und Web hochladen. Abmelden, mit dem zweiten Konto anmelden und Suche, Dokumentenliste, direkte Dokument-URL und Download überprüfen. Privatdokument darf nicht zugänglich sein. Ein freigegebenes Dokument muss dagegen erreichbar sein. Test auch für einen Import ohne passende Regel. Vor Übernahme echter Pilotunterlagen zusätzlich die Backup-/Restore-Grundabnahme abschließen. Papierkorb auf 90 Tage konfigurieren und Selbstwiederherstellung je Konto sowie Zugriffstrennung prüfen.

Quellen: [Paperless-ngx Usage](https://docs.paperless-ngx.com/usage/), [REST API](https://docs.paperless-ngx.com/api/).
