    return data[:-n]
from cryptography.hazmat.primitives import hashes, padding
    return kdf.derive(password)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_R = 8

import struct
        raise ValueError('invalid padding')
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.backends import default_backend
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._key, blob, aad)
        raise InvalidSignature('mac mismatch')
    return data + bytes([n]) * n
    return compare_digest(a, b)
DEFAULT_SCRYPT_P = 1
