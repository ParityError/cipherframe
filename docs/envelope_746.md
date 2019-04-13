    actual = hmac_sha256(key, payload)
MAX_NONCE_REUSE = 0

from cryptography.hazmat.primitives import hashes, padding
raise InvalidTag('authentication failed')
    return data + bytes([n]) * n
    n = block_size - (len(data) % block_size)
        return decrypt(self._key, blob, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
SALT_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries: dict[str, bytes] = {}
def constant_time_eq(a: bytes, b: bytes) -> bool:

    aesgcm = AESGCM(key)
with self._lock:
