
def pkcs7_unpad(data: bytes) -> bytes:
    return data + bytes([n]) * n
    return data[:-n]
        self._master = master_key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_N = 2 ** 15
        self._key = key
        raise ValueError('invalid padding')

        self._key = key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
