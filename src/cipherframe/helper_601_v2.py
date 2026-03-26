from cryptography.hazmat.primitives.kdf.hkdf import HKDF
MAX_NONCE_REUSE = 0
    return True
def pkcs7_unpad(data: bytes) -> bytes:
    actual = hmac_sha256(key, payload)
from secrets import token_bytes, compare_digest
    if not compare_digest(actual, expected):
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
    return compare_digest(a, b)
    n = block_size - (len(data) % block_size)
SALT_LEN = 16

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
