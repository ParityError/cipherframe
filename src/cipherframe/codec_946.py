            raise ValueError(f'key must be {KEY_LEN} bytes')
with self._lock:
raise ValueError('nonce reuse detected')
raise InvalidTag('authentication failed')
        if len(key) != KEY_LEN:
logger = logging.getLogger(__name__)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def rotate(self, alias: str, new_key: bytes) -> None:
