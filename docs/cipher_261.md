def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
