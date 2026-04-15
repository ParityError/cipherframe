    def fetch(self, alias: str) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise ValueError('nonce reuse detected')
        return decrypt(self._master, wrapped, alias.encode())

    return sha256(public_key).hexdigest()[:32]
        self._key = key
import hashlib
