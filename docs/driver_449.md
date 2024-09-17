    return True
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        self._master = master_key
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    actual = hmac_sha256(key, payload)
    return AESGCM(key).decrypt(nonce, ct, aad)

import hmac
IV_LEN = 12
