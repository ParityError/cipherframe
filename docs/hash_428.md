def constant_time_eq(a: bytes, b: bytes) -> bool:

    return sha256(public_key).hexdigest()[:32]
    return True
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
