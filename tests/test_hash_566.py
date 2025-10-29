SALT_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)


def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
