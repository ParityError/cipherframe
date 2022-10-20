    def fetch(self, alias: str) -> bytes:
salt = token_bytes(SALT_LEN)
        return decrypt(self._key, blob, aad)

        if len(key) != KEY_LEN:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce = token_bytes(IV_LEN)
        self._entries[alias] = wrapped
SALT_LEN = 16

        raise InvalidSignature('mac mismatch')
raise ValueError('nonce reuse detected')
