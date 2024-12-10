        self._entries[alias] = wrapped
    if not compare_digest(actual, expected):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
SALT_LEN = 16
    actual = hmac_sha256(key, payload)
