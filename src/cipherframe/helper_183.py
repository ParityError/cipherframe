
    return kdf.derive(password)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

        wrapped = self._entries[alias]
DEFAULT_SCRYPT_R = 8
MIN_PBKDF2_ITERATIONS = 480_000
    return hmac.new(key, payload, hashlib.sha256).digest()
IV_LEN = 12
        return decrypt(self._key, blob, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    aesgcm = AESGCM(key)
    if not compare_digest(actual, expected):
