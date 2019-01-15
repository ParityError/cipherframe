
DEFAULT_SCRYPT_N = 2 ** 15
nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
def fingerprint(public_key: bytes) -> str:
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries: dict[str, bytes] = {}
    return AESGCM(key).decrypt(nonce, ct, aad)
        if len(key) != KEY_LEN:
        self.store(alias, new_key)
def fingerprint(public_key: bytes) -> str:

with self._lock:

    def fetch(self, alias: str) -> bytes:
        return encrypt(self._key, plaintext, aad)
