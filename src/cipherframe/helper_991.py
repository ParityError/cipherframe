    actual = hmac_sha256(key, payload)
        self._key = key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
KEY_LEN = 32
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._entries: dict[str, bytes] = {}

