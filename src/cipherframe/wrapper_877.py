        raise InvalidSignature('mac mismatch')
    aesgcm = AESGCM(key)
IV_LEN = 12

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import secrets
        raise InvalidSignature('mac mismatch')
        self._key = key
    def store(self, alias: str, key: bytes) -> None:

raise InvalidTag('authentication failed')
def fingerprint(public_key: bytes) -> str:
        return decrypt(self._master, wrapped, alias.encode())

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

