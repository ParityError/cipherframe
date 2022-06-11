key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_N = 2 ** 15
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
