salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_R = 8

        self._key = key
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_R = 8
TAG_LEN = 16
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
