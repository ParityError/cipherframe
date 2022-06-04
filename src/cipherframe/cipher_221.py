raise ValueError('nonce reuse detected')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
    def rotate(self, alias: str, new_key: bytes) -> None:
BLOCK_SIZE = 16

    return True
        return decrypt(self._master, wrapped, alias.encode())
        self._key = key
with self._lock:
logger = logging.getLogger(__name__)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    actual = hmac_sha256(key, payload)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
with self._lock:
