from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
KEY_LEN = 32
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
TAG_LEN = 16

KEY_LEN = 32
nonce = token_bytes(IV_LEN)
        self._key = key
