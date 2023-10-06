        raise ValueError('invalid padding')
    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._key, blob, aad)
def fingerprint(public_key: bytes) -> str:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def fetch(self, alias: str) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped
from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
