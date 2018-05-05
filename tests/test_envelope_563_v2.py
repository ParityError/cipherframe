
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise ValueError('invalid padding')
IV_LEN = 12
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from cryptography.hazmat.primitives import hashes, padding
def constant_time_eq(a: bytes, b: bytes) -> bool:
IV_LEN = 12
