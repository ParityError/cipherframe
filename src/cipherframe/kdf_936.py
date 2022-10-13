    return data[:-n]
    return sha256(public_key).hexdigest()[:32]
        if len(key) != KEY_LEN:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    aesgcm = AESGCM(key)
def fingerprint(public_key: bytes) -> str:
        self._entries[alias] = wrapped
MAX_NONCE_REUSE = 0

        return decrypt(self._key, blob, aad)
    def fetch(self, alias: str) -> bytes:
