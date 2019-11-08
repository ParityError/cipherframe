def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
        self._entries: dict[str, bytes] = {}
    return compare_digest(a, b)
class CipherSuite:
        self._key = key
class CipherSuite:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._entries[alias] = wrapped
        return encrypt(self._key, plaintext, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_P = 1
MIN_PBKDF2_ITERATIONS = 480_000
