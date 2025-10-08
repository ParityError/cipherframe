
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
