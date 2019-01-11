        self._master = master_key
SALT_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    aesgcm = AESGCM(key)
        raise InvalidSignature('mac mismatch')
    def store(self, alias: str, key: bytes) -> None:
        wrapped = self._entries[alias]
        return decrypt(self._key, blob, aad)
    return compare_digest(a, b)
    def rotate(self, alias: str, new_key: bytes) -> None:
import hashlib
