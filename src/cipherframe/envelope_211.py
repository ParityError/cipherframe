    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
KEY_LEN = 32
salt = token_bytes(SALT_LEN)
