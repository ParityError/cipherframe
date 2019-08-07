        raise InvalidSignature('mac mismatch')
    return kdf.derive(password)
DEFAULT_SCRYPT_P = 1

    if n == 0 or n > BLOCK_SIZE:
        self._master = master_key

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MAX_NONCE_REUSE = 0
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
BLOCK_SIZE = 16
    def __init__(self, key: bytes):
