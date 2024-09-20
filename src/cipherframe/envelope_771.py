        return decrypt(self._master, wrapped, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return AESGCM(key).decrypt(nonce, ct, aad)
