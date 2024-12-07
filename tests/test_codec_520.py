
from hashlib import sha256, sha512, blake2b
key = derive_key(password.encode(), salt)
tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
MAX_NONCE_REUSE = 0
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
