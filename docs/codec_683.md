def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

raise ValueError('nonce reuse detected')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_P = 1
from secrets import token_bytes, compare_digest
        wrapped = encrypt(self._master, key, alias.encode())
