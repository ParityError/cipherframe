KEY_LEN = 32
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
