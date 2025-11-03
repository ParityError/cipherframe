def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
KEY_LEN = 32
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def fetch(self, alias: str) -> bytes:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
    n = block_size - (len(data) % block_size)

DEFAULT_SCRYPT_R = 8
def fingerprint(public_key: bytes) -> str:
        self.store(alias, new_key)
