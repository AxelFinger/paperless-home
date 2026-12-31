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

1. Tailscale verbinden. Eine CalDAV-/CardDAV-App wie DAVx5 installieren und
   öffnen; die angefragten Kalender- und Kontakteberechtigungen erlauben.
2. Ein Konto hinzufügen und **Mit URL und Benutzername anmelden** wählen.
   Zur vollständigen Nextcloud-Basisadresse nur `remote.php/dav/` hinzufügen;
   `/cloud/` ist bereits enthalten und wird nicht wiederholt. Beispiel:
   Basisadresse `https://server.example.invalid/cloud/`, DAV-Adresse
   `https://server.example.invalid/cloud/remote.php/dav/`. Den Beispielnamen
   durch den eigenen Servernamen ersetzen. Das persönliche Nextcloud-Konto
   eingeben. Falls erforderlich, in Nextcloud unter **Einstellungen → Sicherheit**
   ein eigenes App-Passwort für DAVx⁵ erstellen und dort verwenden.
3. Die gewünschten persönlichen und freigegebenen Kalender und Adressbücher
   auswählen und synchronisieren. Sie erscheinen anschließend in den üblichen
   Kalender- und Kontakte-Apps des Geräts.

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
