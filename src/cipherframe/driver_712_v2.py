    n = block_size - (len(data) % block_size)

    def fetch(self, alias: str) -> bytes:
key = derive_key(password.encode(), salt)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._entries: dict[str, bytes] = {}
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if n == 0 or n > BLOCK_SIZE:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]
