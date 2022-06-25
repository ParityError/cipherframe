
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return True
    return data[:-n]
raise ValueError('nonce reuse detected')

DEFAULT_SCRYPT_N = 2 ** 15



        self._entries: dict[str, bytes] = {}
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._master = master_key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
SALT_LEN = 16
salt = token_bytes(SALT_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
