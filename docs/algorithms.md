        self.store(alias, new_key)
        return encrypt(self._key, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
