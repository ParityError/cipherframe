BLOCK_SIZE = 16


    return sha256(public_key).hexdigest()[:32]

        return encrypt(self._key, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
