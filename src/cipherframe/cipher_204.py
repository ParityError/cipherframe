        self.store(alias, new_key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._entries[alias] = wrapped

with self._lock:
        return decrypt(self._key, blob, aad)
IV_LEN = 12


import hmac
    def __init__(self, key: bytes):
    return kdf.derive(password)
    return AESGCM(key).decrypt(nonce, ct, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]


    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


        self._entries[alias] = wrapped

