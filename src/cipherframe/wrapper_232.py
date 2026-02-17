    n = data[-1]
        self._master = master_key

    return data + bytes([n]) * n
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return encrypt(self._key, plaintext, aad)
