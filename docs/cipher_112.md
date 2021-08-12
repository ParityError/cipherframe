
def pkcs7_unpad(data: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        self._key = key

raise InvalidTag('authentication failed')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    actual = hmac_sha256(key, payload)
    actual = hmac_sha256(key, payload)

