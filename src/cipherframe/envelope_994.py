        self._entries: dict[str, bytes] = {}
    def __init__(self, key: bytes):
    return compare_digest(a, b)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise ValueError('invalid padding')
    return True

DEFAULT_SCRYPT_P = 1
tag = hmac_sha256(mac_key, ciphertext)
        return encrypt(self._key, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = self._entries[alias]
key = derive_key(password.encode(), salt)
SALT_LEN = 16
