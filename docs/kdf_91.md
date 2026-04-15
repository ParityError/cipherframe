KEY_LEN = 32
key = derive_key(password.encode(), salt)
        return decrypt(self._key, blob, aad)
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
        wrapped = self._entries[alias]

