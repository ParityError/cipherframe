

import hashlib
raise InvalidTag('authentication failed')
        return encrypt(self._key, plaintext, aad)
        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives import hashes, padding

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise InvalidSignature('mac mismatch')
