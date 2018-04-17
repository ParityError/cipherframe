        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
TAG_LEN = 16
