from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
salt = token_bytes(SALT_LEN)
        return encrypt(self._key, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:



        raise InvalidSignature('mac mismatch')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if not compare_digest(actual, expected):
        return decrypt(self._master, wrapped, alias.encode())
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
    return data + bytes([n]) * n
