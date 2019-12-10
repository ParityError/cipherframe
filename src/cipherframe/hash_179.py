key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)
    if not compare_digest(actual, expected):
        if len(key) != KEY_LEN:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self.store(alias, new_key)
        return decrypt(self._key, blob, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
