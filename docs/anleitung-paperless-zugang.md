# So öffnest du deine Dokumente

Diese Anleitung führt dich einmalig durch die Einrichtung auf deinem Windows-Computer. Wenn du nicht weiterkommst, bitte die Person um Hilfe, die dir diese Anleitung gegeben hat. Gib ihr keine Passwörter oder Bestätigungscodes.

**Deine persönlichen Angaben erhältst du getrennt von dieser allgemeinen Anleitung:**

- Dein einmaliger Einladungslink: <EINLADUNGSLINK>
- Deine Paperless-Adresse: <PAPERLESS_ADRESSE>
- Dein Paperless-Benutzername: `PAPERLESS_BENUTZER`
- Adresse zum Ändern des Netzlaufwerk-Passworts: <NETZLAUFWERK_ADRESSE>

## Der Weg zu deinen Dokumenten

```text
[Tailscale verbinden]  →  [Paperless im Browser öffnen]  →  [bei Paperless anmelden]
       Schutz                 Webseite                    eigene Dokumente
```

## 1. Einladung öffnen und eigenes Konto verwenden

1. Öffne den **Einladungslink** oben im Browser. Teile ihn nicht mit anderen Personen. Er kann einmal verwendet werden; unbenutzte Einladungen verfallen nach 30 Tagen.
2. Wähle auf der Tailscale-Seite einen eigenen Anmeldedienst, zum Beispiel dein vorhandenes Google- oder Microsoft-Konto, falls angeboten. Melde dich dort mit **deinem eigenen** Konto an. Falls du noch keines hast, erstelle zunächst eines. Verwende nicht das Konto einer anderen Person.
3. Wir empfehlen dir, bei deinem Anmeldedienst die **Zwei-Faktor-Authentifizierung** einzurichten. Sie ist für dein Konto freiwillig und kann auch „Bestätigung in zwei Schritten“ heißen. Folge bei Bedarf den Anweisungen deines Anmeldedienstes. Gib niemandem dein Passwort oder deine Bestätigungscodes.
4. Folge der Einladung auf dem Bildschirm. Sage danach der Person Bescheid, die dir den Link gegeben hat: Deine Mitgliedschaft muss administrativ freigegeben werden. Warte auf deren Rückmeldung. **Erfolg:** Die Einladung wurde angenommen und deine Mitgliedschaft bestätigt. Bis dahin sind die Dokumente noch nicht erreichbar.

## 2. Tailscale auf dem Windows-Computer verbinden

5. Ist Tailscale schon installiert, öffne das Windows-Startmenü und suche nach **Tailscale**. Andernfalls öffne nach Rücksprache mit der Person, die deinen Computer betreut, [tailscale.com/download/windows](https://tailscale.com/download/windows). Wähle **Download**, öffne die heruntergeladene Datei und folge der Installation. Falls Windows eine Administratorbestätigung verlangt, bitte um Hilfe.
6. Öffne **Tailscale**. Klicke gegebenenfalls unten rechts neben der Uhr auf den kleinen Pfeil **^**, um weitere Symbole zu sehen. Klicke auf das Tailscale-Symbol und wähle **Log in** beziehungsweise **Anmelden**.
7. Melde dich im geöffneten Browser mit demselben eigenen Konto wie bei der Einladung an. Bestätige gegebenenfalls die Rückfrage, dass Tailscale geöffnet werden darf. Falls mehrere Netzwerke angeboten werden, wähle das Netzwerk aus deiner Einladung.
8. Sage der betreuenden Person Bescheid, sobald der Computer angemeldet ist: Auch dein Gerät muss administrativ freigegeben werden. Warte auf die Bestätigung. Klicke danach erneut auf das Tailscale-Symbol. Es sollte **Connected** beziehungsweise **Verbunden** anzeigen. **Erfolg:** Tailscale zeigt eine bestehende Verbindung; anschließend muss auch dein Zugriff auf die Dienste freigegeben sein.

## 3. Paperless öffnen

9. Öffne im Browser deine **Paperless-Adresse** von oben. Es erscheint die Paperless-Anmeldeseite.
10. Gib deinen **Paperless-Benutzernamen** und dein bestehendes **Paperless-Passwort** ein. Klicke auf **Anmelden**. **Erfolg:** Du siehst deine Paperless-Startseite. Deine vorhandenen Dokumente erscheinen dort, sobald welche für dich hinterlegt sind.
11. Möchtest du dein Paperless-Passwort ändern, öffne oben rechts das Benutzermenü und wähle **Mein Profil** beziehungsweise **Profil**. Wähle dort die Passwortänderung, gib das bisherige und das neue Passwort ein und speichere. Die genaue Bezeichnung kann je nach Spracheinstellung leicht abweichen.
12. Speichere Paperless als Lesezeichen: Drücke auf der geöffneten Paperless-Seite **Strg + D**, bestätige gegebenenfalls den Namen und klicke **Fertig**. Beim nächsten Mal kannst du das Lesezeichen auswählen.

## 4. Passwort für das Netzlaufwerk ändern

13. Öffne bei verbundenem Tailscale die **Adresse zum Ändern des Netzlaufwerk-Passworts** von oben.
14. Wähle dein eigenes Konto. Gib dein **bisheriges Netzlaufwerk-Passwort** ein und danach zweimal dein neues Passwort. Es muss mindestens 15 Zeichen lang sein; Zeilenumbrüche sind nicht erlaubt. Klicke **Passwort ändern**. **Erfolg:** Die Seite bestätigt die Änderung. Probiere das neue Passwort beim nächsten Zugriff auf dein Netzlaufwerk aus.
15. Wird angezeigt, dass das Ergebnis unklar ist, probiere erst das bisherige und anschließend das neue Passwort. Bitte andernfalls um Hilfe, ohne Passwörter weiterzugeben.

## Drei verschiedene Passwörter

- **Anmeldedienst für Tailscale:** schützt dein persönliches Konto beim gewählten Anbieter; dort kannst du die empfohlene Zwei-Faktor-Authentifizierung einrichten.
- **Paperless:** öffnet deine Dokumente in der Paperless-Webseite.
- **Netzlaufwerk:** öffnet deine Dateien im Windows-Datei-Explorer. Die Änderung auf der Netzlaufwerk-Seite ändert die anderen beiden Passwörter nicht.

## Wenn etwas nicht klappt

- **Seite nicht erreichbar:** Prüfe zuerst deine Internetverbindung. Öffne dann das Tailscale-Symbol unten rechts und wähle, falls angeboten, **Connect** beziehungsweise **Verbinden**. Warte, bis **Connected** beziehungsweise **Verbunden** erscheint, und lade die Seite erneut.
- **Tailscale verbunden, aber Zugriff verweigert:** Deine Mitgliedschaft, dein Gerät oder deine Berechtigung könnte noch auf die Freigabe warten. Bitte die betreuende Person, dies zu prüfen.
- **Paperless-Anmeldung fehlgeschlagen:** Kontrolliere Benutzernamen, Groß-/Kleinschreibung und ob du das Paperless-Passwort statt eines anderen Passworts verwendest.
- **Einladungslink ungültig:** Bitte um einen neuen persönlichen Link; versuche nicht, einen fremden Link zu verwenden.

Tailscale muss verbunden sein, solange du Paperless oder die Passwortseite verwendest. Melde dich gegebenenfalls erneut an, wenn Tailscale dich dazu auffordert.
