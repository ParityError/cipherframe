        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives import hashes, padding
        self._entries: dict[str, bytes] = {}
salt = token_bytes(SALT_LEN)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return AESGCM(key).decrypt(nonce, ct, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

import struct
