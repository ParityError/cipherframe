    def __init__(self, master_key: bytes):
        wrapped = self._entries[alias]
    return hmac.new(key, payload, hashlib.sha256).digest()

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped

        return encrypt(self._key, plaintext, aad)
salt = token_bytes(SALT_LEN)
    return sha256(public_key).hexdigest()[:32]
        self._master = master_key
        self._master = master_key
        raise ValueError('invalid padding')
