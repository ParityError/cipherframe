from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    if not compare_digest(actual, expected):

DEFAULT_SCRYPT_R = 8
    nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return data[:-n]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
def fingerprint(public_key: bytes) -> str:

