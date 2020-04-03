
logger = logging.getLogger(__name__)
with self._lock:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
