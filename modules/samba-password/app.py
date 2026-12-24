"""Password change endpoint adapted from ajabep/smbpasswd-web-light.

Authentication and password updates are performed by Samba's smbpasswd.
"""
import os
import subprocess
from urllib.parse import urlsplit

from flask import Flask, abort, render_template, request

app = Flask(__name__)
app.config.update(MAX_CONTENT_LENGTH=4096, DEBUG=False, PROPAGATE_EXCEPTIONS=False)
USERS = tuple(filter(None, os.environ.get('SMB_ALLOWED_USERS', '').split(',')))
ORIGIN = os.environ.get('PUBLIC_ORIGIN', '')
if len(USERS) != 2 or len(set(USERS)) != 2 or not ORIGIN.startswith('https://'):
    raise RuntimeError('Zwei unterschiedliche Konten und HTTPS-Ursprung konfigurieren')


def valid_password(value):
    if not isinstance(value, str) or not value or any(c in value for c in '\x00\r\n'):
        return False
    try:
        return len(value.encode('utf-8')) <= 127
    except UnicodeEncodeError:
        return False


def same_origin():
    value = request.headers.get('Origin') or request.headers.get('Referer', '')
    try:
        parsed = urlsplit(value)
        return parsed.scheme == 'https' and parsed.netloc == urlsplit(ORIGIN).netloc
    except ValueError:
        return False


@app.after_request
def headers(response):
    response.headers['Cache-Control'] = 'no-store'
    response.headers['Content-Security-Policy'] = "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'"
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['Referrer-Policy'] = 'same-origin'
    return response


@app.route('/', methods=['GET', 'POST'])
@app.route('/netzlaufwerk-passwort/', methods=['GET', 'POST'])
def change_password():
    message = ''
    if request.method == 'POST':
        if not same_origin() or request.mimetype != 'application/x-www-form-urlencoded':
            abort(403)
        if set(request.form) != {'username', 'old', 'new', 'confirm'} or any(len(request.form.getlist(k)) != 1 for k in request.form):
            abort(400)
        username, old, new, confirm = (request.form[k] for k in ('username', 'old', 'new', 'confirm'))
        if username not in USERS or not all(valid_password(p) for p in (old, new, confirm)):
            message = 'Ungültiges Konto oder Passwort. Zeilenumbrüche und Nullzeichen sind nicht erlaubt.'
        elif len(new) < 15 or new != confirm:
            message = 'Das neue Passwort muss mindestens 15 Zeichen haben und mit der Wiederholung übereinstimmen.'
        else:
            try:
                result = subprocess.run(['/usr/bin/smbpasswd', '-s', '-r', '127.0.0.1', '-U', username],
                    input=('\n'.join((old, new, new)) + '\n').encode('utf-8'),
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30, check=False)
                message = 'Das Samba-Passwort wurde geändert.' if result.returncode == 0 else 'Die Änderung ist fehlgeschlagen. Prüfe das bisherige Passwort.'
            except (OSError, subprocess.TimeoutExpired):
                message = 'Das Ergebnis ist unklar. Prüfe, ob das bisherige oder das neue Passwort funktioniert.'
    return render_template('change.html', users=USERS, message=message)


@app.errorhandler(400)
@app.errorhandler(403)
@app.errorhandler(404)
@app.errorhandler(405)
@app.errorhandler(413)
@app.errorhandler(500)
def error_page(error):
    return 'Die Anfrage konnte nicht verarbeitet werden.', error.code, {'Content-Type': 'text/plain; charset=utf-8'}
