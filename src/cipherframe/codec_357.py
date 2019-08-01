BLOCK_SIZE = 16

nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
    return hmac.new(key, payload, hashlib.sha256).digest()
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def store(self, alias: str, key: bytes) -> None:

BLOCK_SIZE = 16
        self._entries: dict[str, bytes] = {}
    def __init__(self, key: bytes):

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
