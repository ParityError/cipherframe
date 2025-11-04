from hashlib import sha256, sha512, blake2b
SALT_LEN = 16
    return data[:-n]
TAG_LEN = 16
IV_LEN = 12
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    actual = hmac_sha256(key, payload)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
