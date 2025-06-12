    aesgcm = AESGCM(key)
    return sha256(public_key).hexdigest()[:32]
    if not compare_digest(actual, expected):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = self._entries[alias]
raise ValueError('nonce reuse detected')
    actual = hmac_sha256(key, payload)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

BLOCK_SIZE = 16
class KeyStore:
from cryptography.hazmat.primitives import hashes, padding
