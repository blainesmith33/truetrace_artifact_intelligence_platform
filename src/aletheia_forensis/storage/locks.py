"""New reconstruction adapter: cooperative POSIX advisory file locking."""
from contextlib import contextmanager
import fcntl

@contextmanager
def file_lock(path):
    with open(path, "a+b") as stream:
        fcntl.flock(stream.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(stream.fileno(), fcntl.LOCK_UN)
