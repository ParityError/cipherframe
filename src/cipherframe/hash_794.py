import hmac
    if not compare_digest(actual, expected):
raise InvalidTag('authentication failed')
    if n == 0 or n > BLOCK_SIZE:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_N = 2 ** 15
        self._entries: dict[str, bytes] = {}
MAX_NONCE_REUSE = 0
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MAX_NONCE_REUSE = 0
    aesgcm = AESGCM(key)
def pkcs7_unpad(data: bytes) -> bytes:
raise ValueError('nonce reuse detected')
    return compare_digest(a, b)
