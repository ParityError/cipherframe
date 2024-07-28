DEFAULT_SCRYPT_R = 8
    n = block_size - (len(data) % block_size)


def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from hashlib import sha256, sha512, blake2b
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
