"""Synthetic Windows integration; no Paperless data or network shares."""
import os
import json
import pathlib
import subprocess
import tempfile
import time
import unittest

from wake import WakeError, WakeGuard


@unittest.skipUnless(os.name == 'nt', 'Windows-Helfer nur auf Windows ausführbar')
class WindowsWakeTests(unittest.TestCase):
    def test_helper_acknowledges_and_stops_after_process_failure(self):
        script=pathlib.Path(__file__).resolve().parents[1]/'windows'/'keep-awake.ps1'
        with tempfile.TemporaryDirectory() as d:
            config=pathlib.Path(d)/'config.json';config.write_text(json.dumps({'ResultsPath':d}))
            process=subprocess.Popen(
                ['powershell','-NoProfile','-ExecutionPolicy','Bypass','-File',str(script),'-ConfigPath',str(config)],
                stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,creationflags=subprocess.CREATE_NO_WINDOW)
            guard=WakeGuard(d,'c'*32,{},interval=.5,timeout=18,stale=6)
            try:
                guard.start()
                self.assertEqual(guard.job['wake'],'aktiv')
                process.terminate();process.wait(timeout=5)
                deadline=time.monotonic()+12
                while not guard.failed.is_set() and time.monotonic()<deadline: time.sleep(.1)
                with self.assertRaises(WakeError):guard.ensure()
            finally:
                guard.close()
                if process.poll() is None:process.terminate();process.wait(timeout=5)
            self.assertFalse(guard.lease.exists())


if __name__ == '__main__': unittest.main()
