    return data[:-n]
class CipherSuite:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

raise InvalidTag('authentication failed')
IV_LEN = 12
from cryptography.hazmat.primitives import hashes, padding
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return True
    def rotate(self, alias: str, new_key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    n = block_size - (len(data) % block_size)
