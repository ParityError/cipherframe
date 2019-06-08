def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
