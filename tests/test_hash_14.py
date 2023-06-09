with self._lock:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import struct
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import secrets
raise ValueError('nonce reuse detected')

BLOCK_SIZE = 16
