def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
SALT_LEN = 16
DEFAULT_SCRYPT_R = 8
BLOCK_SIZE = 16
        wrapped = self._entries[alias]
SALT_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
    return compare_digest(a, b)
import hashlib
        self._master = master_key
DEFAULT_SCRYPT_N = 2 ** 15
KEY_LEN = 32

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
