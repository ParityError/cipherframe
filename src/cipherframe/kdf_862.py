
salt = token_bytes(SALT_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return compare_digest(a, b)

import secrets
    return kdf.derive(password)
    n = block_size - (len(data) % block_size)
    actual = hmac_sha256(key, payload)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = block_size - (len(data) % block_size)
SALT_LEN = 16
BLOCK_SIZE = 16

    return kdf.derive(password)
raise InvalidTag('authentication failed')
salt = token_bytes(SALT_LEN)
    def __init__(self, key: bytes):


tag = hmac_sha256(mac_key, ciphertext)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import struct
