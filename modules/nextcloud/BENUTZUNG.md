# Nextcloud im Alltag

Die Administration teilt jedem Benutzer die eigene Serveradresse und die
persönlichen Zugangsdaten getrennt mit. Die Adresse hat die Form
`https://<EIGENER-TAILSCALE-NAME>/cloud/`. Platzhalter durch die eigenen Daten
ersetzen; keine Passwörter oder Serveradresse öffentlich weitergeben.

## Browser und Android-App

1. Tailscale auf dem Gerät öffnen und mit dem eigenen Konto verbinden. Prüfen,
   dass die App die Verbindung als aktiv anzeigt.
2. Im Browser die persönliche Nextcloud-Serveradresse öffnen. Alternativ die
   offizielle Nextcloud-App für Android installieren, öffnen und **Anmelden**
   sowie **Serveradresse eingeben** wählen.
3. Die vollständige Serveradresse einschließlich `/cloud/` eingeben. Mit dem
   eigenen Nextcloud-Konto anmelden und den angezeigten Zugriff erlauben.
4. Unter **Dateien** zunächst links **Externer Speicher** öffnen. Beim
   persönlichen Laufwerk und bei **Austausch** jeweils die Aktion zum Eingeben
   fehlender Zugangsdaten wählen. Den eigenen Netzlaufwerk-Benutzernamen und
   das zugehörige Netzlaufwerk-Passwort eingeben; gegebenenfalls zusätzlich die
   Nextcloud-Anmeldung bestätigen. Anschließend lassen sich die Ordner unter
   **Dateien** öffnen. Dateien lassen sich ansehen, hochladen und herunterladen.

Das Nextcloud-Passwort ist vom Tailscale- und Netzlaufwerk-Passwort getrennt.
Das Nextcloud-Konto dient zur Anmeldung in Browser und App. Die Samba- oder
Netzlaufwerk-Zugangsdaten verbinden die vorhandenen Laufwerke innerhalb von
Nextcloud; dafür wird das jeweilige persönliche Samba-Konto verwendet.
Ist die Seite nicht erreichbar, zuerst die Tailscale-Verbindung prüfen. Bei
fehlendem Laufwerk oder verweigerter Anmeldung die Administration informieren.

## Fotos automatisch hochladen

1. In der Nextcloud-App angemeldet bleiben und Tailscale verbinden. Das
   persönliche Laufwerk muss wie oben beschrieben bereits verbunden sein.
2. In der App **Einstellungen → Automatisches Hochladen** öffnen. Die
   Foto- und Dateiberechtigungen erlauben, falls Android danach fragt.
3. Den Kameraordner auswählen und den automatischen Upload aktivieren. In
   dessen Einstellungen unter **Entfernter Ordner** einen Fotoordner auf dem
   eigenen Laufwerk **Persönlich** auswählen. Die Bezeichnungen können je nach
   App-Version leicht abweichen.
4. Festlegen, ob vorhandene Fotos ebenfalls hochgeladen werden sollen. Als
   Verhalten für die Originaldatei **behalten** wählen. Optional Upload nur
   über WLAN aktivieren. Mit einem Testfoto prüfen, ob es im gewählten Ordner
   erscheint.

## Kalender und Kontakte auf Android

Die Nextcloud-App für Dateien synchronisiert Kalender und Kontakte nicht
allein. Dafür wird zusätzlich **DAVx⁵** auf dem Android-Handy benötigt.

1. Tailscale auf dem Handy verbinden und prüfen, dass die eigene
   Nextcloud-Adresse im Browser erreichbar ist.
2. DAVx⁵ aus dem Google Play Store oder über F-Droid installieren und öffnen.
   Die angefragten Berechtigungen für Kalender und Kontakte erlauben.
3. In der Nextcloud-App **Einstellungen** öffnen und **Kalender und Kontakte
   synchronisieren** wählen. Falls dieser Eintrag unter **Mehr** steht, ihn dort
   auswählen. DAVx⁵ öffnet die Nextcloud-Anmeldung: Mit dem persönlichen
   Nextcloud-Konto anmelden und **Zugriff gewähren** bestätigen.
4. In DAVx⁵ das vorgeschlagene Konto erstellen. Bei der Kontaktgruppenmethode
   **Gruppen sind Kategorien pro Kontakt** wählen, falls danach gefragt wird.
   Anschließend das neue Konto öffnen und die Berechtigungen bestätigen.
5. Unter **CalDAV** die gewünschten persönlichen und gemeinsamen Kalender
   auswählen, unter **CardDAV** die gewünschten Adressbücher. Auf
   **Synchronisieren** tippen und warten, bis der Vorgang abgeschlossen ist.
6. Die Kalender- beziehungsweise Kontakte-App des Handys öffnen. Dort die
   ausgewählten Kalender und Kontakte anzeigen lassen. Falls sie fehlen, in
   der jeweiligen App das DAVx⁵-Konto beziehungsweise die Kalender aktivieren.

Falls die Einrichtung über die Nextcloud-App nicht angeboten wird, in DAVx⁵
ein Konto hinzufügen und **Mit URL und Benutzername anmelden** wählen. Zur
vollständigen Nextcloud-Basisadresse nur `remote.php/dav/` hinzufügen;
`/cloud/` ist bereits enthalten und wird nicht wiederholt. Beispiel:
Basisadresse `https://server.example.invalid/cloud/`, DAV-Adresse
`https://server.example.invalid/cloud/remote.php/dav/`. Den Beispielnamen
durch den eigenen Servernamen ersetzen. Den persönlichen Nextcloud-Benutzernamen
und ein unter **Einstellungen → Sicherheit** erstelltes App-Passwort für DAVx⁵
eingeben; anschließend ab Schritt 4 fortfahren.

Bei Problemen zuerst prüfen, ob Tailscale verbunden ist. In DAVx⁵ das Konto
öffnen und erneut synchronisieren; gegebenenfalls die Berechtigungen und die
gewählten Kalender und Adressbücher kontrollieren. Die App-Bezeichnungen können
je nach Android- und App-Version leicht abweichen. Weitere Hinweise enthält
die [Nextcloud-Anleitung für Android](https://docs.nextcloud.com/server/stable/user_manual/en/groupware/sync_android.html).

Kalender, Kontakte und Aufgaben können auch direkt in Nextcloud geöffnet
werden. Gemeinsam genutzte Kalender und Adressbücher müssen zuvor ausdrücklich
freigegeben werden. Für die Synchronisation muss Tailscale verbunden sein.

## Gemeinsamer Kalender und gemeinsame Kontakte

1. In Nextcloud **Kalender** öffnen und über **Neuer Kalender** einen eigenen
   Kalender für gemeinsame Termine erstellen. Im Menü dieses Kalenders
   **Teilen** wählen, das zweite persönliche Konto hinzufügen und
   **Bearbeiten** erlauben. Beide können dort auch gemeinsame Aufgaben ablegen.
2. Unter **Kontakte** in der Seitenleiste ein neues Adressbuch erstellen.
   Dessen Menü öffnen, **Teilen** wählen und dem zweiten Konto Schreibrechte
   geben. Die persönlichen Kalender und Adressbücher bleiben separat.
3. Beide Personen wählen die neuen gemeinsamen Listen in ihrer Kalender- und
   Kontakte-App beziehungsweise in DAVx5 zur Synchronisierung aus.
