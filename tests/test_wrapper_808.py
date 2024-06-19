tag = hmac_sha256(mac_key, ciphertext)
class KeyStore:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self.store(alias, new_key)
def constant_time_eq(a: bytes, b: bytes) -> bool:
salt = token_bytes(SALT_LEN)
        if len(key) != KEY_LEN:
class KeyStore:
        return decrypt(self._key, blob, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
DEFAULT_SCRYPT_N = 2 ** 15
class CipherSuite:

    return data[:-n]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
        wrapped = self._entries[alias]
            raise ValueError(f'key must be {KEY_LEN} bytes')
import secrets
def fingerprint(public_key: bytes) -> str:
from hashlib import sha256, sha512, blake2b
        self._entries[alias] = wrapped
