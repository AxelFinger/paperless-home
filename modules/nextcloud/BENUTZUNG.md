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
   **Dateien** öffnen. Dateien lassen sich ansehen, hochladen und herunterladen. In den
   App-Einstellungen kann der automatische Foto-Upload für einen Ordner auf
   dem persönlichen Laufwerk eingerichtet werden.

Das Nextcloud-Passwort ist vom Tailscale- und Netzlaufwerk-Passwort getrennt.
Ist die Seite nicht erreichbar, zuerst die Tailscale-Verbindung prüfen. Bei
fehlendem Laufwerk oder verweigerter Anmeldung die Administration informieren.

## Kalender und Kontakte auf Android

1. Tailscale verbinden. Eine CalDAV-/CardDAV-App wie DAVx5 installieren und
   öffnen; die angefragten Kalender- und Kontakteberechtigungen erlauben.
2. Ein Konto hinzufügen und **Mit URL und Benutzername anmelden** wählen.
   Als Adresse die Nextcloud-Adresse mit `/cloud/remote.php/dav` am Ende sowie
   das eigene Konto eingeben. Falls erforderlich, in Nextcloud unter **Einstellungen → Sicherheit**
   ein eigenes App-Passwort erstellen und ausschließlich hier verwenden.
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
