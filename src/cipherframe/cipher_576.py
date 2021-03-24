        return decrypt(self._master, wrapped, alias.encode())

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
