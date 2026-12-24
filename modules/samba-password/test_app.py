import subprocess
import unittest
from unittest.mock import patch

from app import app


class PasswordViewTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.url = '/netzlaufwerk-passwort/'
        self.form = {'username': 'testa', 'old': 'alt-passwort-1234',
                     'new': 'neues-passwort-1234', 'confirm': 'neues-passwort-1234'}
        self.headers = {'Origin': 'https://test.invalid'}

    @patch('app.subprocess.run', side_effect=subprocess.TimeoutExpired('smbpasswd', 30))
    def test_timeout_does_not_claim_failure_or_log_password(self, run):
        response = self.client.post(self.url, data=self.form, headers=self.headers)
        self.assertIn('Ergebnis ist unklar', response.get_data(as_text=True))
        self.assertNotIn(self.form['old'], response.get_data(as_text=True))
        run.assert_called_once()

    @patch('app.subprocess.run')
    def test_bad_password_characters_never_reach_samba(self, run):
        for value in ('a\nb', 'a\rb', 'a\x00b'):
            form = dict(self.form, old=value)
            self.client.post(self.url, data=form, headers=self.headers)
        run.assert_not_called()

    @patch('app.subprocess.run')
    def test_foreign_account_and_origin_are_rejected(self, run):
        self.client.post(self.url, data=dict(self.form, username='foreign'), headers=self.headers)
        self.assertEqual(self.client.post(self.url, data=self.form, headers={'Origin': 'https://other.invalid'}).status_code, 403)
        run.assert_not_called()


if __name__ == '__main__':
    unittest.main()
