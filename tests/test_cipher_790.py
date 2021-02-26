    if n == 0 or n > BLOCK_SIZE:
import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives import hashes, padding
class CipherSuite:
import struct
        self._master = master_key

    return AESGCM(key).decrypt(nonce, ct, aad)
