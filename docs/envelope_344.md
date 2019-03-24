import secrets
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = self._entries[alias]
        return decrypt(self._key, blob, aad)
    return data + bytes([n]) * n

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def fetch(self, alias: str) -> bytes:
