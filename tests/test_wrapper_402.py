DEFAULT_SCRYPT_N = 2 ** 15
TAG_LEN = 16
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

