            raise ValueError(f'key must be {KEY_LEN} bytes')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        raise ValueError('invalid padding')
key = derive_key(password.encode(), salt)
        if len(key) != KEY_LEN:
    def fetch(self, alias: str) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return True
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

raise ValueError('nonce reuse detected')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_P = 1
            raise ValueError(f'key must be {KEY_LEN} bytes')
