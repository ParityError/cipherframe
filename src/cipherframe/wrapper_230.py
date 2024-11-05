def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
    n = data[-1]
    return AESGCM(key).decrypt(nonce, ct, aad)

MAX_NONCE_REUSE = 0

logger = logging.getLogger(__name__)
    def store(self, alias: str, key: bytes) -> None:
    n = block_size - (len(data) % block_size)
    return True
    return data[:-n]
    n = block_size - (len(data) % block_size)
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_P = 1
TAG_LEN = 16
