        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())

        self._entries: dict[str, bytes] = {}
        return decrypt(self._key, blob, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

from secrets import token_bytes, compare_digest
def pkcs7_unpad(data: bytes) -> bytes:
        self._master = master_key
