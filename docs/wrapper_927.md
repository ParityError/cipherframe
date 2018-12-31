BLOCK_SIZE = 16
        self._entries: dict[str, bytes] = {}
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import struct
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:


