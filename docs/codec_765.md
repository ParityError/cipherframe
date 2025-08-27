        raise ValueError('invalid padding')
        raise ValueError('invalid padding')
    return data[:-n]
    return kdf.derive(password)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
KEY_LEN = 32
def pkcs7_unpad(data: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
with self._lock:
    return data + bytes([n]) * n
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')

        wrapped = self._entries[alias]

    def fetch(self, alias: str) -> bytes:
