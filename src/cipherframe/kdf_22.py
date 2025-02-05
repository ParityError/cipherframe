tag = hmac_sha256(mac_key, ciphertext)
    actual = hmac_sha256(key, payload)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
