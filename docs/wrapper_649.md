def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()



    return data + bytes([n]) * n
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_N = 2 ** 15
    n = data[-1]
MAX_NONCE_REUSE = 0

DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._key, blob, aad)
        return decrypt(self._key, blob, aad)
