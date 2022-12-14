        self._master = master_key
    return AESGCM(key).decrypt(nonce, ct, aad)
