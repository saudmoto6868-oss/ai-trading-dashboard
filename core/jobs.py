"""Background job: single-flight, interval-based, stoppable."""
import threading

MIN_INTERVAL_S = 60


class Job:
    # shortcut: no hard timeout (Python threads cannot be killed); single-flight only.
    # upgrade to a subprocess runner if a job can hang.
    def __init__(self, name, fn, interval_s):
        if interval_s < MIN_INTERVAL_S:
            raise ValueError(f"interval must be >= {MIN_INTERVAL_S}s")
        self.name = name
        self.fn = fn
        self.interval_s = interval_s
        self._stop = threading.Event()
        self._thread = None

    def start(self):
        if self._thread and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = threading.Thread(target=self._loop, name=self.name, daemon=True)
        self._thread.start()

    def stop(self):
        self._stop.set()

    def _loop(self):
        while not self._stop.is_set():
            try:
                self.fn()
            except Exception as exc:  # keep the loop alive, report via fn's own logging
                print(f"[{self.name}] error: {exc}")
            self._stop.wait(self.interval_s)
