    def __init__(self, key: bytes):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives import hashes, padding
nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n

BLOCK_SIZE = 16
    return data + bytes([n]) * n
    return data[:-n]
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_N = 2 ** 15
        raise InvalidSignature('mac mismatch')

