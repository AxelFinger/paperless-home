import json
import pathlib
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

import app
from wake import WakeError, WakeGuard


class WakeTests(unittest.TestCase):
    def test_ack_loss_and_cleanup(self):
        with tempfile.TemporaryDirectory() as d:
            state = {}
            guard = WakeGuard(d, 'a' * 32, state, interval=.02, timeout=1, stale=.12)
            stop = threading.Event()
            def watcher():
                while not stop.is_set():
                    try:
                        lease = json.loads(guard.lease.read_text())
                        guard.ack.write_text(json.dumps({'state':'active','sequence':lease['sequence']}))
                    except (OSError, ValueError):
                        pass
                    time.sleep(.01)
            thread=threading.Thread(target=watcher,daemon=True);thread.start()
            try:
                guard.start()
                self.assertEqual(state['wake'],'aktiv')
                stop.set();thread.join()
                deadline=time.monotonic()+1
                while not guard.failed.is_set() and time.monotonic()<deadline: time.sleep(.01)
                with self.assertRaises(WakeError): guard.ensure()
                self.assertEqual(state['wake'],'verloren')
            finally:
                stop.set();thread.join();guard.close()
            self.assertFalse(guard.lease.exists());self.assertFalse(guard.ack.exists())

    def test_missing_ack_does_not_start_and_cleans_up(self):
        with tempfile.TemporaryDirectory() as d:
            guard=WakeGuard(d,'b'*32,{},interval=.02,timeout=.1,stale=.1)
            with self.assertRaises(WakeError): guard.start()
            self.assertFalse(guard.lease.exists())

    def test_saved_pending_proposal_prevents_reanalysis(self):
        with tempfile.TemporaryDirectory() as d, patch.object(app,'OUT',pathlib.Path(d)):
            f=pathlib.Path(d)/'10'/'old'/'ergebnisse.json';f.parent.mkdir(parents=True)
            f.write_text(json.dumps({'schema':'paperless-ki/1','owner':10,'items':[{'id':7,'owner':10}]}))
            self.assertEqual(app.previously_saved(10),{7})
            self.assertEqual(app.previously_saved(11),set())
            f.write_text('{')
            with self.assertRaises(app.Problem): app.previously_saved(10)


if __name__ == '__main__': unittest.main()
