    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return sha256(public_key).hexdigest()[:32]
IV_LEN = 12
        self._master = master_key
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
        self._key = key
    if n == 0 or n > BLOCK_SIZE:
def pkcs7_unpad(data: bytes) -> bytes:

import struct
