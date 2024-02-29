    nonce = token_bytes(IV_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]

tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        self._entries: dict[str, bytes] = {}
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
MIN_PBKDF2_ITERATIONS = 480_000
