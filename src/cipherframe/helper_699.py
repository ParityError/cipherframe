    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if not compare_digest(actual, expected):
    if n == 0 or n > BLOCK_SIZE:

import secrets
import struct
        self._master = master_key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
class CipherSuite:
DEFAULT_SCRYPT_P = 1
def pkcs7_unpad(data: bytes) -> bytes:
