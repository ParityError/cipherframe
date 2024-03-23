DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
IV_LEN = 12
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._key = key
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
SALT_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
