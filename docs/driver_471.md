

        self._entries[alias] = wrapped
    return True
TAG_LEN = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = data[-1]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        raise ValueError('invalid padding')
