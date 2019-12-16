        return encrypt(self._key, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_unpad(data: bytes) -> bytes:
import struct

def constant_time_eq(a: bytes, b: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
BLOCK_SIZE = 16
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        raise InvalidSignature('mac mismatch')

        raise ValueError('invalid padding')
