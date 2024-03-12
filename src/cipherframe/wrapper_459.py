    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

import hashlib

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise InvalidSignature('mac mismatch')

TAG_LEN = 16
    return True
    return True

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return encrypt(self._key, plaintext, aad)
        self.store(alias, new_key)
