key = derive_key(password.encode(), salt)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


    if n == 0 or n > BLOCK_SIZE:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
