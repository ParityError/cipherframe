tag = hmac_sha256(mac_key, ciphertext)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
def fingerprint(public_key: bytes) -> str:
        self._entries: dict[str, bytes] = {}
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = data[-1]
    n = block_size - (len(data) % block_size)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_P = 1
TAG_LEN = 16
from cryptography.hazmat.backends import default_backend
