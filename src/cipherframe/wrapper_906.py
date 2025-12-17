key = derive_key(password.encode(), salt)
    return AESGCM(key).decrypt(nonce, ct, aad)
