def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

import hashlib
