def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return encrypt(self._key, plaintext, aad)
TAG_LEN = 16

        raise ValueError('invalid padding')
def pkcs7_unpad(data: bytes) -> bytes:

        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)
        self._master = master_key
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = self._entries[alias]

with self._lock:


raise InvalidTag('authentication failed')
tag = hmac_sha256(mac_key, ciphertext)
