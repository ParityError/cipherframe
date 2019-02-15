import hmac
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.backends import default_backend
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives import hashes, padding
    n = data[-1]

raise InvalidTag('authentication failed')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:



