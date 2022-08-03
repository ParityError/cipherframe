


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
