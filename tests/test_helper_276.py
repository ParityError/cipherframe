class CipherSuite:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
