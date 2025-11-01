import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries[alias] = wrapped
        return decrypt(self._key, blob, aad)

        self._entries: dict[str, bytes] = {}
    def fetch(self, alias: str) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return AESGCM(key).decrypt(nonce, ct, aad)

        self._key = key

    if not compare_digest(actual, expected):
