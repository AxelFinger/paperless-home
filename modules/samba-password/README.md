# Samba-Passwortverwaltung

Die angepasste Oberfläche basiert auf [smbpasswd-web-light](https://github.com/ajabep/smbpasswd-web-light), Stand `15f5a6b96b9147a88f4f91bfaa7b9d67a5d78373`. Unsere Anpassungen stehen unter der [MIT-Lizenz](LICENSE). Der Lizenztext des verwendeten Forks bleibt als [Unlicense](LICENSE.upstream-unlicense) erhalten. Der Fork geht auf [smbpasswd-web](https://github.com/0x3333/smbpasswd-web) zurück; dessen [MIT-Lizenzhinweis](LICENSE.upstream-mit) ist ebenfalls beigefügt. Oberfläche und Ablauf wurden für diese Installation vereinfacht und ins Deutsche übersetzt. Für die Passwortprüfung und -änderung wird ausschließlich `smbpasswd -s -r 127.0.0.1 -U …` verwendet. Das bisherige Samba-Passwort ist erforderlich. Linux-, SSH- und Paperless-Passwörter werden nicht geändert (`unix password sync = No` auf dem geprüften Server).

## Einrichtung und Betrieb

Voraussetzungen sind ein funktionierender lokaler Samba-Dienst mit bestehender Namenszuordnung, Docker auf der Daten-SSD und ein privater Tailscale-Serve-Zugang mit HTTPS. Keine Ports über LAN oder Internet freigeben. Die beiden Samba-Namen in der folgenden lokalen Konfiguration durch die tatsächlich vorhandenen Anmeldenamen ersetzen. Die Datei enthält keine Passwörter und gehört trotzdem nicht ins Repository.

1. Das Modul auf die Daten-SSD kopieren und in dessen Verzeichnis eine nur für Administratoren lesbare `.env` anlegen:

   ```text
   SMB_ALLOWED_USERS=benutzer-a,benutzer-b
   PUBLIC_ORIGIN=https://SERVER.TAILNET.ts.net
   ```

2. `sudo docker compose up -d --build` ausführen. Das Image verwendet eine unprivilegierte Benutzerkennung, ein schreibgeschütztes Root-Dateisystem und keine Linux-Capabilities. Der Dienst bindet nur `127.0.0.1:8137`. Host-Netzwerk ist erforderlich, damit `smbpasswd` das nur lokal beziehungsweise im LAN gebundene Samba erreicht. Der Dienst verarbeitet keine Paperless-Daten.
3. Die zusätzliche Route mit `sudo tailscale serve --bg --set-path=/netzlaufwerk-passwort/ http://127.0.0.1:8137` einrichten. Die bestehende Route `/` muss erhalten bleiben. `sudo tailscale serve status` auf ausschließlich privates Serve und beide Routen prüfen. Der Aufruf erfolgt über `https://SERVER.TAILNET.ts.net/netzlaufwerk-passwort/`. Funnel bleibt aus.
4. Bei Updates das referenzierte Basisimage und die festgelegten Abhängigkeiten bewusst prüfen, Image neu bauen und gezielte Funktionstests mit temporären Samba-Konten durchführen. Lokale `.env` und Samba-Namenszuordnung für den Wiederaufbau geschützt dokumentieren; keine Passwörter in Konfiguration, Logs oder Repository ablegen.

Die Seite akzeptiert nur die beiden lokal konfigurierten Konten. Samba prüft das bisherige Passwort; wer dieses kennt, kann das zugehörige Passwort ändern. Ein separates Anmeldeverfahren gibt es nicht. Neue Passwörter müssen mindestens 15 Zeichen haben, die UTF-8-Kodierung darf höchstens 127 Bytes umfassen. Zeilenumbrüche und Nullzeichen sind wegen des zeilenbasierten `smbpasswd`-Eingabeformats ausgeschlossen. Bei einer Zeitüberschreitung ist das Ergebnis unklar: Prüfen, ob das alte oder neue Passwort funktioniert, bevor ein weiterer Versuch unternommen wird.

## Gezielte Abnahme und Grenzen

- Mit zwei temporären Konten wurden native Passwortänderung, bestehende Namenszuordnung, deutsche Sonderzeichen, falsches bisheriges Passwort und Zugriff auf ein fremdes Konto geprüft. Die Konten und die temporäre Zuordnung wurden entfernt.
- Die Weboberfläche wurde mit temporären Konten auf erfolgreiche Änderung, UTF-8, Kontobeschränkung, fehlerhafte Passwörter, fremden Origin, verbotene Steuerzeichen und fehlende Formulardaten geprüft. Gesonderte automatisierte Tests prüfen den Zeitüberschreitungsfall. Die Testpasswörter waren nicht im Containerprotokoll enthalten.
- HTTPS-Aufruf vom vorhandenen Administrationslaptop und die Bindung an Loopback wurden geprüft. Die bestehende Paperless-Route blieb in der Serve-Konfiguration erhalten. Der Betreiber bestätigt den eingerichteten geschützten Zugang des zweiten Kontos; ein gesonderter praktischer Test dieser Passwortseite mit dem zweiten Konto wurde beim letzten Abgleich nicht nachgewiesen.
- Eine Änderung der persönlichen Passwörter wurde bei der Abnahme nicht durchgeführt. Deshalb ist deren spätere tatsächliche Änderung durch die jeweiligen Benutzer noch nicht praktisch abgenommen.
