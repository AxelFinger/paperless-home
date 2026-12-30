"""Short-lived activity lease on the existing authenticated exchange share."""
import json
import math
import os
import threading
import time
from pathlib import Path


class WakeError(Exception):
    pass


class WakeGuard:
    """Publish a renewable lease and require a fresh Windows acknowledgement."""

    def __init__(self, root, job_id, job, interval=5, timeout=30, stale=25):
        self.folder = Path(root) / '.wake'
        self.job_id = job_id
        self.lease = self.folder / (job_id + '.0.lease.json')
        self.leases = []
        self.ack = self.folder / (job_id + '.ack.json')
        self.job = job
        self.interval, self.timeout, self.stale = interval, timeout, stale
        self.stop = threading.Event()
        self.ready = threading.Event()
        self.failed = threading.Event()
        self.thread = None
        self.seq = 0
        self.last_ack = 0.0
        self.last_ack_seq = 0

    def _write(self):
        # A new name per renewal avoids stale Windows SMB content caching when
        # files are written locally on the server. Incomplete JSON is ignored.
        self.lease = self.folder / (self.job_id + '.' + str(self.seq) + '.lease.json')
        with open(self.lease, 'x', encoding='utf-8') as f:
            json.dump({'sequence': self.seq, 'expires': time.time() + self.stale + self.interval * 2}, f)
            f.flush()
            os.fsync(f.fileno())
        self.leases.append(self.lease)
        keep = max(8, math.ceil((self.stale + 15) / self.interval))
        while len(self.leases) > keep:
            old = self.leases.pop(0)
            old.unlink(missing_ok=True)

    def _loop(self):
        try:
            while not self.stop.is_set():
                self.seq += 1
                self._write()
                try:
                    with open(self.ack, encoding='utf-8') as f:
                        ack = json.load(f)
                    tolerance=max(3,math.ceil(self.stale/self.interval)+2)
                    if (ack.get('state') == 'active' and type(ack.get('sequence')) is int
                            and self.seq - tolerance <= ack['sequence'] <= self.seq
                            and ack['sequence'] > self.last_ack_seq):
                        self.last_ack = time.monotonic()
                        self.last_ack_seq = ack['sequence']
                        self.job['wake'] = 'aktiv'
                        self.ready.set()
                except (OSError, ValueError, TypeError):
                    pass
                if self.ready.is_set() and time.monotonic() - self.last_ack > self.stale:
                    self.job['wake'] = 'verloren'
                    self.failed.set()
                    return
                self.stop.wait(self.interval)
        except OSError:
            self.job['wake'] = 'fehler'
            self.failed.set()

    def start(self):
        self.folder.mkdir(mode=0o770, parents=True, exist_ok=True)
        self.job['wake'] = 'warte auf Modellrechner'
        self.thread = threading.Thread(target=self._loop, daemon=True)
        self.thread.start()
        deadline = time.monotonic() + self.timeout
        while not self.ready.wait(min(.2, max(0, deadline - time.monotonic()))):
            if self.failed.is_set() or time.monotonic() >= deadline:
                self.close()
                raise WakeError('Wachhalten nicht bestätigt; Analyse nicht gestartet. Verbindung und Windows-Helfer prüfen.')
        self.ensure()

    def ensure(self):
        if self.failed.is_set():
            raise WakeError('Wachhalten nicht mehr bestätigt; Analyse wird sicher angehalten.')

    def close(self):
        self.stop.set()
        if self.thread:
            self.thread.join(timeout=self.interval + 2)
        for path in (*self.leases, self.ack):
            try:
                path.unlink(missing_ok=True)
            except OSError:
                pass  # The expired lease is ignored by the Windows helper.
        if self.job.get('wake') == 'aktiv':
            self.job['wake'] = 'freigegeben'
