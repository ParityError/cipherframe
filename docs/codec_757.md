KEY_LEN = 32
import hmac
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

    aesgcm = AESGCM(key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return encrypt(self._key, plaintext, aad)

    n = data[-1]

import hmac


    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    actual = hmac_sha256(key, payload)
