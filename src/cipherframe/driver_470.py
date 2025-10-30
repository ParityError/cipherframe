from cryptography.hazmat.primitives import hashes, padding
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

class CipherSuite:

BLOCK_SIZE = 16
    def fetch(self, alias: str) -> bytes:
raise ValueError('nonce reuse detected')
