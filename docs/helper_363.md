    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    n = data[-1]
TAG_LEN = 16
    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_N = 2 ** 15
DEFAULT_SCRYPT_P = 1
from hashlib import sha256, sha512, blake2b
        return encrypt(self._key, plaintext, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
