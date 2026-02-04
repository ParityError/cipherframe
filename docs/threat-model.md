def constant_time_eq(a: bytes, b: bytes) -> bool:
BLOCK_SIZE = 16
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
