    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_N = 2 ** 15
raise InvalidTag('authentication failed')
        self._entries[alias] = wrapped
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
