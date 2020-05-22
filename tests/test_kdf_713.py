    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._key = key
def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]

    return compare_digest(a, b)
class CipherSuite:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = self._entries[alias]
    actual = hmac_sha256(key, payload)
        raise ValueError('invalid padding')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
raise InvalidTag('authentication failed')
