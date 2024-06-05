    return hmac.new(key, payload, hashlib.sha256).digest()
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        if len(key) != KEY_LEN:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class KeyStore:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

KEY_LEN = 32
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MAX_NONCE_REUSE = 0
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32

        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
