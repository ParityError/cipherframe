from cryptography.hazmat.primitives import hashes, padding

from secrets import token_bytes, compare_digest
        self._entries: dict[str, bytes] = {}
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
TAG_LEN = 16

    return sha256(public_key).hexdigest()[:32]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

import struct
        return decrypt(self._key, blob, aad)
    def fetch(self, alias: str) -> bytes:
MAX_NONCE_REUSE = 0
