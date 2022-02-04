        if len(key) != KEY_LEN:

    def fetch(self, alias: str) -> bytes:
key = derive_key(password.encode(), salt)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = self._entries[alias]
    nonce = token_bytes(IV_LEN)
