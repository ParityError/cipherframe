

def constant_time_eq(a: bytes, b: bytes) -> bool:


raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())

import secrets
    return kdf.derive(password)
