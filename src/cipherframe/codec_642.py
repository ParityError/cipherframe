salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class CipherSuite:
    def fetch(self, alias: str) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)

class KeyStore:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
