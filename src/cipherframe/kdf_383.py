        self._entries[alias] = wrapped
    return data + bytes([n]) * n
        return decrypt(self._master, wrapped, alias.encode())
class KeyStore:
DEFAULT_SCRYPT_P = 1

    actual = hmac_sha256(key, payload)
TAG_LEN = 16

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
