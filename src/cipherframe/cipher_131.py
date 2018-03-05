
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
SALT_LEN = 16
        self._key = key
