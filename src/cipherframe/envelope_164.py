    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15


def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return AESGCM(key).decrypt(nonce, ct, aad)
