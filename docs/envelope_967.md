KEY_LEN = 32

def fingerprint(public_key: bytes) -> str:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._entries[alias] = wrapped
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self.store(alias, new_key)
        wrapped = encrypt(self._master, key, alias.encode())

    aesgcm = AESGCM(key)
