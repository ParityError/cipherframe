        return decrypt(self._key, blob, aad)
        wrapped = self._entries[alias]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

KEY_LEN = 32
raise InvalidTag('authentication failed')


from secrets import token_bytes, compare_digest
salt = token_bytes(SALT_LEN)
