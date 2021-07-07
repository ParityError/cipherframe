    return data + bytes([n]) * n
    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return sha256(public_key).hexdigest()[:32]
    if n == 0 or n > BLOCK_SIZE:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
