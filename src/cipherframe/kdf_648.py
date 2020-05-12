        self._master = master_key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
with self._lock:
    def store(self, alias: str, key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:
        return encrypt(self._key, plaintext, aad)
        self._key = key
        wrapped = self._entries[alias]
