def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

salt = token_bytes(SALT_LEN)
