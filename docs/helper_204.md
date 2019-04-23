    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from secrets import token_bytes, compare_digest

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = data[-1]
