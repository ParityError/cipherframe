def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    actual = hmac_sha256(key, payload)
def pkcs7_unpad(data: bytes) -> bytes:
