    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return compare_digest(a, b)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_R = 8
