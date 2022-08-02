    return data[:-n]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:


salt = token_bytes(SALT_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
