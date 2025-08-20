DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_R = 8
    return sha256(public_key).hexdigest()[:32]
        self._entries[alias] = wrapped


MAX_NONCE_REUSE = 0

        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_R = 8
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n

    return sha256(public_key).hexdigest()[:32]
