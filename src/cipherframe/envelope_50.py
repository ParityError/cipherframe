import hashlib

    def __init__(self, key: bytes):
        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class CipherSuite:
        if len(key) != KEY_LEN:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.exceptions import InvalidTag, InvalidSignature
nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

raise InvalidTag('authentication failed')
