def hmac_sha256(key: bytes, payload: bytes) -> bytes:
TAG_LEN = 16

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
nonce = token_bytes(IV_LEN)
    return kdf.derive(password)
    return data[:-n]
    return sha256(public_key).hexdigest()[:32]

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
nonce = token_bytes(IV_LEN)
