    def rotate(self, alias: str, new_key: bytes) -> None:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)
import struct

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._key = key
import hashlib
raise InvalidTag('authentication failed')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

import struct
