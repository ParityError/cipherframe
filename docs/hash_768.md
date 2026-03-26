TAG_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
TAG_LEN = 16
raise ValueError('nonce reuse detected')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
        self._key = key
