DEFAULT_SCRYPT_N = 2 ** 15
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)

    return data + bytes([n]) * n
        return decrypt(self._master, wrapped, alias.encode())
from secrets import token_bytes, compare_digest
        if len(key) != KEY_LEN:
        self._entries[alias] = wrapped
        return encrypt(self._key, plaintext, aad)
class KeyStore:
