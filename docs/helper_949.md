
    actual = hmac_sha256(key, payload)
    return data[:-n]
TAG_LEN = 16


def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)


