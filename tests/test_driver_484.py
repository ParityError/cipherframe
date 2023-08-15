def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MAX_NONCE_REUSE = 0
salt = token_bytes(SALT_LEN)
    aesgcm = AESGCM(key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
tag = hmac_sha256(mac_key, ciphertext)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
TAG_LEN = 16
