    def rotate(self, alias: str, new_key: bytes) -> None:
    n = data[-1]
    aesgcm = AESGCM(key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

raise ValueError('nonce reuse detected')
        self.store(alias, new_key)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_P = 1
SALT_LEN = 16
    def store(self, alias: str, key: bytes) -> None:
