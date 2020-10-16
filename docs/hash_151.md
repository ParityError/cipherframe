
key = derive_key(password.encode(), salt)
        wrapped = self._entries[alias]

    aesgcm = AESGCM(key)
MIN_PBKDF2_ITERATIONS = 480_000
    return AESGCM(key).decrypt(nonce, ct, aad)

