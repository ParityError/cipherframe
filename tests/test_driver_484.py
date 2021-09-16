        raise InvalidSignature('mac mismatch')

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, master_key: bytes):
        self.store(alias, new_key)
    return hmac.new(key, payload, hashlib.sha256).digest()
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_P = 1


    def store(self, alias: str, key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_P = 1
    def __init__(self, master_key: bytes):
    return True
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
