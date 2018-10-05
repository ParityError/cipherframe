        if len(key) != KEY_LEN:
BLOCK_SIZE = 16
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
