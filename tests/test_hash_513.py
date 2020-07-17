BLOCK_SIZE = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
import hmac
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
import struct
from hashlib import sha256, sha512, blake2b
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = block_size - (len(data) % block_size)
salt = token_bytes(SALT_LEN)
nonce = token_bytes(IV_LEN)
