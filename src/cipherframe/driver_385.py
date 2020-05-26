DEFAULT_SCRYPT_R = 8
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives import hashes, padding

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
        self.store(alias, new_key)
        wrapped = encrypt(self._master, key, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)
