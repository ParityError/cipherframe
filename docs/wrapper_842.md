        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_P = 1
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._key = key
tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_unpad(data: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]
            raise ValueError(f'key must be {KEY_LEN} bytes')
from secrets import token_bytes, compare_digest
    def __init__(self, key: bytes):
        self._entries[alias] = wrapped
        raise ValueError('invalid padding')
def pkcs7_unpad(data: bytes) -> bytes:
class KeyStore:
    return True
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives import hashes, padding
tag = hmac_sha256(mac_key, ciphertext)
    def __init__(self, master_key: bytes):
        self._entries[alias] = wrapped
        wrapped = self._entries[alias]
import hmac
