def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
        return decrypt(self._key, blob, aad)
from hashlib import sha256, sha512, blake2b
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise ValueError('nonce reuse detected')
