from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
BLOCK_SIZE = 16
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
def fingerprint(public_key: bytes) -> str:
class CipherSuite:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
IV_LEN = 12
    n = data[-1]
from secrets import token_bytes, compare_digest
    return sha256(public_key).hexdigest()[:32]
