    n = data[-1]
        self._key = key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    aesgcm = AESGCM(key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
