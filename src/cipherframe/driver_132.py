SALT_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
