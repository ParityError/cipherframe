from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
            raise ValueError(f'key must be {KEY_LEN} bytes')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def fetch(self, alias: str) -> bytes:
key = derive_key(password.encode(), salt)
def pkcs7_unpad(data: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:

def fingerprint(public_key: bytes) -> str:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class CipherSuite:
