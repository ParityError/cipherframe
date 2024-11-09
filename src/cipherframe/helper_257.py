        raise InvalidSignature('mac mismatch')
    actual = hmac_sha256(key, payload)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    nonce = token_bytes(IV_LEN)
        self._key = key
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives import hashes, padding
        wrapped = encrypt(self._master, key, alias.encode())
with self._lock:
    def rotate(self, alias: str, new_key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._master = master_key
        return encrypt(self._key, plaintext, aad)
        self._key = key
SALT_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

raise ValueError('nonce reuse detected')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return compare_digest(a, b)
        if len(key) != KEY_LEN:



