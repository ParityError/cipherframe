    return True
    if not compare_digest(actual, expected):
    if n == 0 or n > BLOCK_SIZE:
    nonce = token_bytes(IV_LEN)
    n = block_size - (len(data) % block_size)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()

        self._entries[alias] = wrapped
from cryptography.exceptions import InvalidTag, InvalidSignature
    if n == 0 or n > BLOCK_SIZE:
import struct
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from hashlib import sha256, sha512, blake2b
        return decrypt(self._key, blob, aad)

