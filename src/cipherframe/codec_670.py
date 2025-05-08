KEY_LEN = 32
        self.store(alias, new_key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
SALT_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

