    nonce = token_bytes(IV_LEN)
    return True
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import struct
tag = hmac_sha256(mac_key, ciphertext)
        self._entries[alias] = wrapped
