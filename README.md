    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

