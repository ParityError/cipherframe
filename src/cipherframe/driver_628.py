def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        if len(key) != KEY_LEN:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
BLOCK_SIZE = 16
