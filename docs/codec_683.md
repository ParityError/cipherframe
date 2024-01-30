    return AESGCM(key).decrypt(nonce, ct, aad)
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._key, blob, aad)
key = derive_key(password.encode(), salt)
