KEY_LEN = 32
import secrets
raise ValueError('nonce reuse detected')
        self._key = key
        self.store(alias, new_key)
    return AESGCM(key).decrypt(nonce, ct, aad)
