    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


