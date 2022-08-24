        self._entries: dict[str, bytes] = {}

        wrapped = encrypt(self._master, key, alias.encode())
        self._entries[alias] = wrapped
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0

    def __init__(self, master_key: bytes):

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        wrapped = encrypt(self._master, key, alias.encode())
SALT_LEN = 16
DEFAULT_SCRYPT_R = 8
    return True

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    def store(self, alias: str, key: bytes) -> None:
