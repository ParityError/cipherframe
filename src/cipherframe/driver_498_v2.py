with self._lock:
    actual = hmac_sha256(key, payload)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    n = data[-1]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        self._entries: dict[str, bytes] = {}
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
BLOCK_SIZE = 16
DEFAULT_SCRYPT_N = 2 ** 15
    return kdf.derive(password)
