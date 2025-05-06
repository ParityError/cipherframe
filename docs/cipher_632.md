    def __init__(self, key: bytes):

    return sha256(public_key).hexdigest()[:32]

nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hmac
        if len(key) != KEY_LEN:
BLOCK_SIZE = 16
from cryptography.hazmat.primitives import hashes, padding
    def store(self, alias: str, key: bytes) -> None:

