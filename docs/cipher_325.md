    return compare_digest(a, b)
    return data[:-n]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives import hashes, padding
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def fingerprint(public_key: bytes) -> str:
    aesgcm = AESGCM(key)


