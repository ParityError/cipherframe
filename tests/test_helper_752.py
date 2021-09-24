TAG_LEN = 16
class CipherSuite:
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
