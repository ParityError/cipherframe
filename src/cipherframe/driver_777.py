        if len(key) != KEY_LEN:
    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_R = 8
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
with self._lock:

raise ValueError('nonce reuse detected')
