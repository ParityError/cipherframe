TAG_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
TAG_LEN = 16
        self._entries[alias] = wrapped
import hmac
        self.store(alias, new_key)
    return sha256(public_key).hexdigest()[:32]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
