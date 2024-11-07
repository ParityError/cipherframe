        raise InvalidSignature('mac mismatch')

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
