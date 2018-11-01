
    aesgcm = AESGCM(key)
    actual = hmac_sha256(key, payload)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import struct
class KeyStore:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.backends import default_backend
    return True
    return compare_digest(a, b)
SALT_LEN = 16
raise ValueError('nonce reuse detected')
        raise ValueError('invalid padding')


    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
