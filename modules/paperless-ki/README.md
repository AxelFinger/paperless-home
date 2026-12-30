# Paperless KI

Eine kleine, gesonderte Oberfläche für Analyse, Vorschau und bestätigte Übernahme. Sie verwendet die bestehende Paperless-Sitzung und keine eigene Benutzerverwaltung. **Status:** Der Dienst ist als Pilot auf dem Referenzsystem vorhanden. Folgeanalyse, Import und automatisches Wachhalten des Modellrechners werden in V1.1 fertiggestellt (Issue #10) und sind keine V1.0-Abschlussvoraussetzung. Eine synthetische Analyse und ein bestätigter Import wurden auf dem Zielsystem geprüft; das ist keine vollständige Abnahme aller Pilotfunktionen.

## Bedienung des vorhandenen Piloten

1. Mit dem dafür freigeschalteten persönlichen Konto über privates HTTPS bei Paperless anmelden und die lokal mitgeteilte KI-Adresse öffnen. Das zweite Konto bleibt bis zur bewussten Freigabe gesperrt. Der Modellrechner muss eingeschaltet, erreichbar und für die nachstehend beschriebene lokale Verarbeitung vorbereitet sein. **Automatisches Wachhalten ist nicht als umgesetzt nachgewiesen.**
2. Unter **Analyse** ist **Folgeanalyse · KI ausstehend** auswählbar. Seiten- und Kontextgrenze beachten und **Analyse starten** wählen. Nur eigene Dokumente mit dem Status-Tag werden berücksichtigt; die frühere Erstanalyse nicht erneut starten. Längere oder unklare Dokumente können zurückgestellt werden. Fortschritt und technische Fehler zeigt die Oberfläche an.
3. Nach Ende des Laufs die angezeigte Ergebnisablage im Austausch öffnen. Sie liegt unter `paperless-ki/results` in einem konto- und laufbezogenen Unterordner; die Ergebnisdatei heißt `ergebnisse.json`. Während eines laufenden Vorgangs nichts verschieben. Die Ablage ist für beide Austauschberechtigten lesbar und enthält möglicherweise vertrauliche Vorschläge.
4. Unter **Import → Ergebnisdatei auswählen** die gespeicherte Datei laden. Pro Dokument Vorschlag prüfen und bei Bedarf bearbeiten oder ausschließen. **Änderungen überprüfen** zeigt die Zusammenfassung; erst **Jetzt übernehmen** ändert Paperless. Dabei erfolgt kein erneuter Modellaufruf. Neue Korrespondenten vor Bestätigung prüfen, gleichzeitiges Bearbeiten derselben Dokumente vermeiden.
5. Nach erfolgreicher Übernahme den Posteingang und das Ergebnis kontrollieren. Die Vorschlagsdateien danach bewusst in den persönlichen Ordner verschieben; sie sind dort ebenfalls nicht automatisch gesichert. Eine Empfehlung zur Originalaufbewahrung ist keine Vernichtungsfreigabe.

Die getrennte Funktion **Jahres-Tags** zeigt nur vorhandene Tags zur bestätigten Auswahl; das Dokumentdatum ist ein Hinweis und wird nicht verändert. Diese Schritte beschreiben die vorhandene Oberfläche, keine vollständige Abnahme ihrer Folgeanalyse oder ihres Imports. [Administration](../../docs/07-administration.md) · [Sicherungsumfang](../../docs/05-backup-und-restore.md#sicherungsumfang-auf-einen-blick).

### Wenn ein Lauf oder Import abbricht

- Bei Seitenlimit, unbekannter Seitenzahl oder konservativer Kontextgrenze bleibt das betreffende Dokument zurückgestellt. Keine automatische Kürzung oder Zerlegung; Grenzen nur nach Prüfung von Modell und verfügbarem Speicher ändern.
- Bei fehlender Verbindung den Modellrechner, dessen lokale Ollama-Verarbeitung, die private Verbindung und die eigene Paperless-Sitzung prüfen lassen. Eine abgelaufene Sitzung kann einen Lauf unterbrechen; gespeicherte Ergebnisse erhalten und zunächst prüfen.
- Meldet die Oberfläche ein gespeichertes Ergebnis bei ungewissem Status, das vorhandene Ergebnis und den aktuellen Status in Paperless prüfen. Nicht allein aus einer Fehlermeldung folgern, dass keine Änderung erfolgt ist.
- Ein unterbrochener Import kann bereits einzelne Dokumente oder neue Korrespondenten geändert haben. Die gemeldeten Teilergebnisse und betroffenen Dokumente prüfen, bevor erneut bestätigt wird. Keine vertraulichen Dateiinhalte oder Protokolle veröffentlichen.

## Bedienung und Grenzen

- Folgeanalyse verarbeitet ausschließlich eigene Dokumente mit dem vorhandenen Status `System: KI ausstehend`. Die Erstanalyse ist pro Konto separat freizuschalten und für das Pilotkonto zunächst gesperrt: Die frühere Erstanalyse wird nicht wiederholt.
- Vollständiger OCR-Text wird ohne Aufteilung an das konfigurierte Modell geschickt. Seiten- und Kontextlimit sind einstellbar. Dokumente, die das Seitenlimit oder die konservative Byte-Grenze überschreiten, bleiben unbearbeitet; das ist keine Zusicherung, dass jede Modellimplementierung ihren Kontext korrekt behandelt.
- Analyseergebnisse werden vor dem Entfernen des KI-Status im Austauschordner gespeichert. `Posteingang` bleibt bis zur bestätigten erfolgreichen Übernahme erhalten. Die Ergebnisdateien können vertrauliche Metadaten enthalten und sind nach Abschluss vom Anwender in den persönlichen Ordner zu verschieben. Nicht während eines aktiven Laufs verschieben. Sie sind nicht automatisch im Paperless-Backup enthalten.
- Die Importvorschau erlaubt Änderungen und den Ausschluss einzelner Dokumente. Nur bestehende sichtbare Tags und Dokumenttypen sind verwendbar. Neue Korrespondenten werden angezeigt und erst bei bestätigtem Import als persönliche Objekte angelegt. Beim Import wird kein Modell aufgerufen.
- Die drei vereinbarten Original-Tags werden wiederverwendet; `Original entbehrlich` muss manuell bestätigt werden und ist keine Vernichtungsfreigabe. Bereits gesetzte Original- und Jahres-Tags werden im Vorschlag beibehalten.
- Die getrennte Funktion für Jahres-Tags benötigt keinen Modellaufruf. Ein vorhandener Jahres-Tag bleibt erhalten. Das gespeicherte Dokumentdatum ist nur ein unverbindlicher Vorschlag; das Ausstellungs- oder Versandjahr muss anhand des Dokuments geprüft und ausdrücklich bestätigt werden. Es werden nur vorhandene Jahres-Tags angeboten und das Paperless-Dokumentdatum wird nicht verändert. Unklare Fälle bleiben unbearbeitet.
- Der Import ist keine Transaktion. Bereits gespeicherte Dokumente oder neu angelegte Korrespondenten bleiben bei einem Fehler erhalten; `Posteingang` wird erst nach bestätigtem Speichern entfernt. Der Änderungsstand wird vor dem Schreiben geprüft, aber ein gleichzeitiges Bearbeiten zwischen Prüfung und Schreiben kann technisch nicht atomar ausgeschlossen werden. Während des Imports Dokumente nicht parallel bearbeiten.
- Paperless kann bei einer Statusänderung einen HTTP-Fehler melden, nachdem die Datenbankänderung bereits gespeichert wurde, etwa wenn die anschließende Suchindex-Aktualisierung fehlschlägt. Der Lauf hält dann an, prüft den Status lesend nach und meldet das Ergebnis und gegebenenfalls den HTTP-Status. Ein erneuter Schreibversuch findet nicht automatisch statt. Das Laufprotokoll enthält ausschließlich technische Fehlerkategorien, keine Dokumentinhalte oder Metadaten. Bei abweichendem Referenzstand den Vorschlag vor der Übernahme erneut prüfen.
- Ein Web-Upload erhält den KI-Status nicht automatisch. Die Anwendung verändert keine Import-Workflows oder Zugriffsrechte. Laufende Sitzungen werden nur vorübergehend im Arbeitsspeicher gehalten; Abmeldung, Sitzungsablauf oder Neustart können einen Lauf unterbrechen.

## Einrichtung auf dem Referenzsystem

Der Dienst setzt die bestehende Paperless- und Docker-Installation, den geprüften SSD-Mount sowie die vorhandene Austauschfreigabe und deren Mountschutz voraus. Der Quellcode liegt im eigens dafür angelegten Austausch-Unterordner `paperless-ki`, die Ergebnisse in dessen Unterordner `results`. Das lokale Verzeichnis `/etc/paperless-ki` ist nur für die Administration lesbar; Konfiguration und Ergebnisse gehören nicht ins Repository.

Die Datei `/etc/paperless-ki/config.env` enthält lokal `PAPERLESS_KI_UID`, `PAPERLESS_KI_GID`, `RESULT_HOST_PATH`, `PUBLIC_ORIGIN`, `OLLAMA_BASE`, `OLLAMA_MODEL`, `ALLOWED_USER_IDS`, `INITIAL_ALLOWED_USER_IDS` und `OLLAMA_LOCAL_VERIFIED`. Die ID-Liste enthält zunächst nur das erste reguläre Paperless-Konto; kein Administratorkonto. `INITIAL_ALLOWED_USER_IDS` bleibt leer. Die UID gehört einem vorhandenen unprivilegierten Systemkonto, die GID der Austauschgruppe. `PUBLIC_ORIGIN` enthält die bestehende private HTTPS-Origin ohne Pfad. `OLLAMA_BASE` ist der numerische private Tailscale-Endpunkt des Laptops. Keine Passwörter oder Paperless-Token in diese Datei eintragen.

Das Image wird ohne zusätzliche Pakete aus dem im Dockerfile gepinnten Python-Basisimage gebaut. Die bereitgestellte `paperless-ki.service` prüft vor jedem Start beide bestehenden Mountschutz-Skripte, bindet den Dienst an den Austausch-Mount und startet den Container ohne Root. Die Docker-Neustartautomatik ist ausgeschaltet, damit sie den Mountschutz nicht umgeht. Der Container lauscht ausschließlich auf `127.0.0.1:8110`; die bestehende private HTTPS-Origin leitet `/ki/` auf diesen Port weiter. Andere Serve-Pfade bleiben erhalten. Die lokale Konfiguration und die Tailscale-Grants müssen vor Änderungen geprüft und lokal gesichert werden.

Nach Anlage des geschützten Ergebnisordners und der lokalen Konfiguration können die vorhandenen Schutzprüfungen, der Build und der Dienst wie folgt ausgeführt werden. Ein bestehendes Zielverzeichnis oder eine bestehende Konfiguration vorher prüfen und nicht überschreiben:

```sh
sudo /usr/local/libexec/check-home-server-mount
sudo /usr/local/libexec/check-share-mount exchange
sudo docker compose --project-directory /srv/shares/austausch/paperless-ki --env-file /etc/paperless-ki/config.env build --pull=false
sudo install -m 644 /srv/shares/austausch/paperless-ki/paperless-ki.service /etc/systemd/system/paperless-ki.service
sudo systemctl daemon-reload
sudo systemctl enable --now paperless-ki.service
sudo systemctl status paperless-ki.service
```

Die HTTPS-Route nur ergänzen, nachdem die bestehende Serve-Konfiguration geprüft wurde: `sudo tailscale serve --bg --set-path=/ki/ http://127.0.0.1:8110`. Anschließend alle zuvor vorhandenen Routen und den privaten Status prüfen. Für den geschützten Modellzugang ist auf dem Laptop eine eigene Serve-TCP-Weiterleitung auf Ollamas Loopback-Port sowie ein entsprechend eng begrenzter Tailscale-Grant erforderlich; tatsächliche Gerätekennungen und Adressen bleiben lokal.

Vor echten Dokumenten ist auf dem Ollama-Rechner zu prüfen, dass Cloud-Funktionen dauerhaft deaktiviert sind, der laufende Server dies bestätigt und das konfigurierte Modell lokal vorhanden ist. Die Verbindung vom Pi führt ausschließlich über einen privaten, per Grant auf die beteiligten Geräte und den benötigten TCP-Port beschränkten Tailscale-Serve-Tunnel zum Loopback-Port von Ollama. `OLLAMA_LOCAL_VERIFIED=1` ist eine administrative Freigabe nach diesen Prüfungen, kein automatischer Beweis. Keine öffentlichen Anwendungs- oder Modellports öffnen.

Der bestehende Paperless-Login und CSRF müssen über die tatsächliche HTTPS-Route funktionieren. Aufruf und Import prüfen das angemeldete Konto und den Eigentümer; das zweite Konto bleibt bis zur bewussten Freigabe gesperrt. Die gemeinsamen Ergebnisordner sind von den für die Austauschfreigabe berechtigten Personen lesbar. Nicht autorisierte Benutzer oder Programme auf dem Laptop und kompromittierte Geräte sind durch die Anwendung allein nicht isoliert.

## Betrieb, Tests und Wiederherstellung

```sh
python -m unittest discover -s tests -v
node --check static/app.js
```

Die automatisierten Tests verwenden synthetische Daten und simulierte Paperless- und Ollama-Endpunkte. Zusätzlich wurden echte Sitzung, CSRF, privates Routing sowie Analyse und Import eines synthetischen Dokuments auf dem Zielsystem geprüft. Für diesen Einzeltest wurde die Auswahl vorübergehend auf das Testdokument beschränkt, damit keine produktiven Dokumente verarbeitet werden; der ursprüngliche Dienststand wurde danach wiederhergestellt. Die vollständige Abnahme von Folgeanalyse und Import bleibt V1.1. Der Anwender startet Analyse und Import getrennt und prüft Vorschläge vor der Übernahme. Keine echten Dokumente zur Fehleranalyse in Protokolle oder das Repository übernehmen.

Verwaltungsbefehle, die Paperless-Dokumente oder den Suchindex verändern, müssen unter der konfigurierten Paperless-Dienstkennung ausgeführt werden. Ein als Root ausgeführter Verwaltungsprozess kann sonst root-eigene Indexdateien erzeugen und spätere reguläre Schreibzugriffe blockieren. Bei einem entsprechenden Fehler den Mount und die Eigentümer des Suchindex gezielt prüfen und nur die betroffenen Rechte korrigieren; Dokumentdateien und bestehende Ergebnisse unangetastet lassen.

Ein untersuchter Folgeanalyselauf brach nach einem HTTP-500-Fehler der Paperless-Dokumenten-API ab. Die Datenbank hatte den Status-Tag bereits entfernt, aber die Aktualisierung des Suchindexes war wegen root-eigener Indexdateien fehlgeschlagen. Die Ursache war ein zuvor von der Administration als Root ausgeführter Verwaltungsprozess. Die betroffenen Indexbesitzrechte wurden auf die konfigurierte Dienstkennung korrigiert und eine direkte, gezielte Indexaktualisierung unter dieser Kennung erfolgreich geprüft. Die gespeicherte Ergebnisdatei blieb unverändert und konnte sowohl in der Weboberfläche als auch mit dem installierten Vorschaucode und lesenden Paperless-Abfragen geladen werden. Der Referenzstand ist älter und der Vorschlag benötigt eine manuelle Original-Tag-Auswahl; die anschließende Validierung wurde ausschließlich im Speicher erfolgreich geprüft. Eine Übernahme wurde nicht ausgelöst.

Zur Wiederherstellung den geprüften Quellcode und die Dienstdatei aus dem Repository bereitstellen, die lokale Konfiguration geschützt neu erstellen oder aus einer gesonderten geschützten Sicherung wiederherstellen und die tatsächlichen Werte sowie die aktuelle private Serve- und Grant-Konfiguration prüfen. **Die Aufnahme der neuen lokalen Konfiguration in das bestehende Backup ist noch nicht geprüft.** Nach erfolgreicher Mountprüfung Image und Dienst erneut einrichten. Eine Wiederherstellung der Ergebnisdateien erfordert deren eigene Sicherung; aus Paperless-Dokumenten allein lassen sich nicht bestätigte Vorschläge nicht rekonstruieren. Bestehende Paperless-Volumes und -Workflows bleiben unverändert.
