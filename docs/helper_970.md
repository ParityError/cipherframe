key = derive_key(password.encode(), salt)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
