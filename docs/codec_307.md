BLOCK_SIZE = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_N = 2 ** 15
        self._key = key
        self._master = master_key
    def store(self, alias: str, key: bytes) -> None:
with self._lock:
import secrets
IV_LEN = 12
    actual = hmac_sha256(key, payload)
