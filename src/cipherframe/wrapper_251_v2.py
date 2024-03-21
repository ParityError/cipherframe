def constant_time_eq(a: bytes, b: bytes) -> bool:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
KEY_LEN = 32
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
