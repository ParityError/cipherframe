def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return decrypt(self._key, blob, aad)

from hashlib import sha256, sha512, blake2b
    if not compare_digest(actual, expected):
key = derive_key(password.encode(), salt)
