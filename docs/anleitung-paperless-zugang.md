# Dokumente und Netzlaufwerke im Alltag

Diese Anleitung gilt für beide persönlichen Konten. Wenn etwas nicht klappt, hilft die Person, die den Server betreut. **Passwörter und Bestätigungscodes niemals weitergeben.**

Du erhältst deine eigenen Angaben getrennt von dieser Anleitung: die Paperless-Adresse, deinen Paperless-Benutzernamen, die Adresse der Netzlaufwerk-Passwortseite sowie die Namen oder Adressen deines persönlichen Laufwerks und des Austauschs. Frage bei Bedarf auch nach deinem Scannerprofil. Die Angaben gehören nicht in dieses öffentliche Beispiel.

Es gibt drei verschiedene Zugänge: das Konto deines **Tailscale-Anmeldedienstes**, dein **Paperless-Konto** und dein **Netzlaufwerk-Konto**. Eine Passwortänderung bei einem davon ändert die anderen Passwörter nicht.

## 1. Tailscale verbinden

1. Öffne auf deinem Computer **Tailscale**. Unter Windows findest du das Symbol rechts unten neben der Uhr, gegebenenfalls hinter dem Pfeil **^**.
2. Wähle bei Bedarf **Log in** oder **Anmelden** und melde dich mit deinem eigenen Tailscale-Konto an. Wähle das Netzwerk aus deiner Einladung.
3. Wähle, falls angezeigt, **Connect** oder **Verbinden**. **Connected** oder **Verbunden** zeigt, dass die Verbindung steht. Die betreuende Person muss Mitgliedschaft, Gerät und benötigte Zugriffe freigeben.

Wenn du noch keine Einladung oder kein freigegebenes Gerät hast, bitte die betreuende Person um Hilfe. Tailscale kann auf Windows nach Rücksprache von der [offiziellen Downloadseite](https://tailscale.com/download/windows) installiert werden; eventuell ist eine Administratorbestätigung erforderlich. Die zusätzliche Zwei-Faktor-Bestätigung beim eigenen Anmeldedienst wird empfohlen.

## 2. Paperless öffnen

1. Öffne bei verbundenem Tailscale deine **Paperless-Adresse** im Browser.
2. Gib deinen persönlichen Paperless-Benutzernamen und dein Paperless-Passwort ein und klicke **Anmelden**. Die Startseite erscheint.
3. Speichere die Seite bei Bedarf mit **Strg + D** als Lesezeichen. Öffne sie später über dieses Lesezeichen.
4. Für eine Passwortänderung öffne oben rechts dein Benutzermenü und **Mein Profil** beziehungsweise **Profil**. Wähle die Passwortänderung und speichere sie. Bezeichnungen können je nach Spracheinstellung leicht abweichen.

## 3. Dokument einscannen

1. Lege das Papier in den Scanner ein.
2. Wähle auf dem Startbildschirm **dein eigenes Scannerprofil**. Der Scan startet bei eingerichtetem Schnellversand unmittelbar.
3. Warte die Erfolgsmeldung ab und öffne anschließend Paperless. Die Verarbeitung und Texterkennung können etwas dauern; prüfe den Posteingang.
4. Kontrolliere, ob das Dokument lesbar ist und zu deinem Konto gehört. Bewahre das Papieroriginal auf, bis du selbst über seine Aufbewahrung entschieden hast. Ein Hinweis oder Tag ist keine automatische Erlaubnis zur Vernichtung.

Die Profilauswahl ordnet den Scan einem Konto zu; sie prüft nicht, wer vor dem Gerät steht. Falls der Scan nicht erscheint, bitte die Administration um Hilfe. Bei Ausfall des Servers kann am Scanner über **Speichergerät** ein PDF auf einen eingesteckten USB-Stick gescannt werden. Später meldest du dich bei Paperless an, lädst die Datei bewusst selbst hoch und prüfst das Ergebnis.

## 4. Dokumente finden und bearbeiten

1. Gib einen Suchbegriff in die Suche von Paperless ein und starte die Suche. Du kannst auch die Dokumentenliste und ihre Filter verwenden.
2. Wähle ein Dokument, um es zu öffnen. Prüfe bei Bedarf Datum, Titel, Korrespondent, Dokumenttyp und Tags; ändere deine eigenen Angaben und speichere sie.
3. Wenn du das Dokument geprüft hast, kannst du den Tag **Posteingang** entfernen. Bei unklaren Angaben lasse es zur späteren Prüfung dort.
4. Dokumente des anderen Kontos erscheinen nur, wenn sie gezielt für dich freigegeben wurden. Wird ein erwartetes Dokument nicht angezeigt, frage die betreuende Person nach der Freigabe.

Für eine gespeicherte Ansicht stelle Suche und Filter in der Dokumentenliste ein. Wähle die Funktion zum **Speichern der Ansicht**, vergib einen Namen und bestätige. Danach kannst du die Ansicht erneut auswählen. Die genaue Schaltflächenbezeichnung kann je nach Spracheinstellung abweichen.

## 5. Persönliches Netzlaufwerk und Austausch öffnen

1. Öffne im eigenen Netzwerk den Windows-**Datei-Explorer**.
2. Gib die von der Administration mitgeteilte Adresse deines persönlichen Laufwerks oben in die Adressleiste ein und bestätige. Für gemeinsame Dateien öffne stattdessen die Adresse des **Austauschs**.
3. Falls Windows fragt, gib deinen persönlichen Netzlaufwerk-Benutzernamen und das zugehörige Passwort ein. Dein persönliches Laufwerk ist für dein Konto; im Austausch können beide Personen Dateien lesen und ändern.
4. Wenn gewünscht, wähle unter **Dieser PC → Netzlaufwerk verbinden** einen Laufwerksbuchstaben und trage die mitgeteilte Adresse ein.

Die Freigaben sind im lokalen Netz eingerichtet. Für einen Zugriff von außerhalb ist zusätzlich ein tatsächlich eingerichteter und freigegebener Zugangsweg nötig; eine verbundene Tailscale-App allein garantiert keinen Laufwerkszugriff. Frage im Zweifel die Administration. Die allgemeinen Laufwerke werden vom Paperless-Backup **nicht** gesichert.

## 6. Netzlaufwerk-Passwort ändern

1. Öffne bei verbundenem Tailscale die von der Administration mitgeteilte **Passwortseite**.
2. Wähle dein eigenes Konto. Gib das bisherige Netzlaufwerk-Passwort und zweimal das neue Passwort ein. Das neue Passwort benötigt mindestens 15 Zeichen; Zeilenumbrüche sind nicht erlaubt.
3. Klicke **Passwort ändern** und warte auf die Bestätigung. Verwende beim nächsten Zugriff das neue Netzlaufwerk-Passwort.
4. Wird das Ergebnis als unklar angezeigt, probiere zunächst das bisherige und anschließend das neue Passwort. Bitte andernfalls um Hilfe, ohne Passwörter mitzuteilen.

## 7. Versehentlich gelöschtes Dokument

1. Öffne in Paperless den **Papierkorb**. Falls er nicht sofort sichtbar ist, öffne das Navigationsmenü; die genaue Position kann von der Darstellung abhängen.
2. Suche dein Dokument, wähle es aus und klicke **Wiederherstellen**. Prüfe anschließend, ob es wieder in deiner Dokumentenliste erscheint.
3. Der Papierkorb ist auf 90 Tage eingestellt. Ist das Dokument dort nicht mehr vorhanden oder wurde es endgültig gelöscht, bitte die Administration um Wiederherstellung aus einer geeigneten Sicherung. Ein Backup enthält nur den Stand zum jeweiligen Sicherungszeitpunkt.

## Wenn etwas nicht klappt

- **Paperless oder Passwortseite nicht erreichbar:** Internetverbindung und anschließend Tailscale-Symbol prüfen. Bei Bedarf **Verbinden** wählen und die Seite erneut laden.
- **Tailscale verbunden, Zugriff trotzdem verweigert:** Mitgliedschaft, Gerät oder Dienstfreigabe können fehlen. Die Administration prüfen lassen.
- **Anmeldung scheitert:** Benutzername und Groß-/Kleinschreibung prüfen. Das passende Passwort für Paperless beziehungsweise das Netzlaufwerk verwenden.
- **Dokument oder Scan fehlt:** richtiges Konto und Scannerprofil prüfen, etwas warten und den Posteingang ansehen. Keine wiederholten Scans erzeugen, bevor die Administration nachgesehen hat.
- **Netzlaufwerk nicht erreichbar:** Netzwerkverbindung und mitgeteilte Adresse prüfen. Eine veränderte Serveradresse oder ein fehlendes Laufwerk muss die Administration beheben.
- **Einladung ungültig:** eine neue persönliche Einladung anfordern; keinen fremden Link verwenden.

Tailscale muss für Paperless und die Passwortseite verbunden sein. Die [Administration](07-administration.md) kümmert sich um Rechte, Dienste, Sicherungen und technische Störungen; du musst dafür keine Befehle eingeben.
