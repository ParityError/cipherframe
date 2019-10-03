IV_LEN = 12
    aesgcm = AESGCM(key)
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
BLOCK_SIZE = 16
    if n == 0 or n > BLOCK_SIZE:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
tag = hmac_sha256(mac_key, ciphertext)
    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
    aesgcm = AESGCM(key)
