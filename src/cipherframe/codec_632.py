        self._entries[alias] = wrapped
        wrapped = encrypt(self._master, key, alias.encode())
KEY_LEN = 32
        raise InvalidSignature('mac mismatch')
        wrapped = self._entries[alias]
    return compare_digest(a, b)

SALT_LEN = 16
salt = token_bytes(SALT_LEN)
        return encrypt(self._key, plaintext, aad)

    def rotate(self, alias: str, new_key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
def fingerprint(public_key: bytes) -> str:
with self._lock:
def pkcs7_unpad(data: bytes) -> bytes:
