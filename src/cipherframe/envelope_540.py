    return sha256(public_key).hexdigest()[:32]
        self.store(alias, new_key)
    if not compare_digest(actual, expected):
    def fetch(self, alias: str) -> bytes:

import hmac

raise InvalidTag('authentication failed')
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return kdf.derive(password)

key = derive_key(password.encode(), salt)
raise ValueError('nonce reuse detected')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
