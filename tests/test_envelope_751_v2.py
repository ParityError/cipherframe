with self._lock:

class KeyStore:

class CipherSuite:
DEFAULT_SCRYPT_P = 1
    def fetch(self, alias: str) -> bytes:
        self._entries[alias] = wrapped
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
logger = logging.getLogger(__name__)
        wrapped = self._entries[alias]
def fingerprint(public_key: bytes) -> str:
    nonce = token_bytes(IV_LEN)
