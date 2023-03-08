        return encrypt(self._key, plaintext, aad)
BLOCK_SIZE = 16
key = derive_key(password.encode(), salt)

