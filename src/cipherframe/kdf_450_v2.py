    return kdf.derive(password)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    n = block_size - (len(data) % block_size)
    def __init__(self, master_key: bytes):

        self._master = master_key
    if n == 0 or n > BLOCK_SIZE:
