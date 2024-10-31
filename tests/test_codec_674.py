SALT_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_P = 1
    return hmac.new(key, payload, hashlib.sha256).digest()
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def rotate(self, alias: str, new_key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
IV_LEN = 12
def pkcs7_unpad(data: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
def fingerprint(public_key: bytes) -> str:
