from pathlib import Path
import time
import os

class LockError(RuntimeError):
    pass

class FileLock:
    def __init__(self, lock_path: Path):
        self.lock_path = lock_path
        self.fd = None

    def acquire(self, timeout: float | None = None):
        start = time.time()
        self.lock_path.parent.mkdir(parents=True, exist_ok=True)

        while True:
            try:
                self.fd = os.open(
                    self.lock_path,
                    os.O_CREAT | os.O_EXCL | os.O_RDWR,
                )
                return
            except FileExistsError:
                if timeout is not None and time.time() - start > timeout:
                    raise LockError(f"Could not acquire lock: {self.lock_path}")
                time.sleep(0.05)

    def release(self):
        if self.fd is not None:
            os.close(self.fd)
            os.unlink(self.lock_path)
            self.fd = None

    def __enter__(self):
        self.acquire()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.release()