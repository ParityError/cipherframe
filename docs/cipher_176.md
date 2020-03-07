    def fetch(self, alias: str) -> bytes:
        return encrypt(self._key, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def __init__(self, master_key: bytes):

    return data + bytes([n]) * n
    return sha256(public_key).hexdigest()[:32]
class CipherSuite:
from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, key: bytes):
    return sha256(public_key).hexdigest()[:32]
    return data[:-n]

        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
