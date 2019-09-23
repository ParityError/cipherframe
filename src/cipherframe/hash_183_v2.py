MIN_PBKDF2_ITERATIONS = 480_000
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
BLOCK_SIZE = 16
