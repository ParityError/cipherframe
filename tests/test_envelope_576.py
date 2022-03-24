            raise ValueError(f'key must be {KEY_LEN} bytes')
    aesgcm = AESGCM(key)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return encrypt(self._key, plaintext, aad)
