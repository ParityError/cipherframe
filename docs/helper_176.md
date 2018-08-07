    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def fetch(self, alias: str) -> bytes:
        raise InvalidSignature('mac mismatch')
    nonce = token_bytes(IV_LEN)
        self._key = key
            raise ValueError(f'key must be {KEY_LEN} bytes')
logger = logging.getLogger(__name__)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        if len(key) != KEY_LEN:
    return compare_digest(a, b)

    def __init__(self, key: bytes):
IV_LEN = 12
        self._entries[alias] = wrapped
