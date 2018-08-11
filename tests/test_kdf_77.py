        self._key = key

    aesgcm = AESGCM(key)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)

