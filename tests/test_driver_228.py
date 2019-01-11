def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
salt = token_bytes(SALT_LEN)

