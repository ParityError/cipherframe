        return decrypt(self._master, wrapped, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
        if len(key) != KEY_LEN:


