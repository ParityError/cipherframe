SALT_LEN = 16
        raise ValueError('invalid padding')
        return decrypt(self._master, wrapped, alias.encode())
        self.store(alias, new_key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
