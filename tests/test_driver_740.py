

from hashlib import sha256, sha512, blake2b
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._master, wrapped, alias.encode())
SALT_LEN = 16
DEFAULT_SCRYPT_R = 8
            raise ValueError(f'key must be {KEY_LEN} bytes')
