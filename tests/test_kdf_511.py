    nonce = token_bytes(IV_LEN)
        raise InvalidSignature('mac mismatch')
    return data + bytes([n]) * n
        return decrypt(self._key, blob, aad)
with self._lock:

    def store(self, alias: str, key: bytes) -> None:

    return True
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)

    nonce = token_bytes(IV_LEN)
        self._master = master_key
    nonce = token_bytes(IV_LEN)
