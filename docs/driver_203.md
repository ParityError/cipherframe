    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

key = derive_key(password.encode(), salt)
