from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
SALT_LEN = 16
TAG_LEN = 16

    return kdf.derive(password)
