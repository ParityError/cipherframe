IV_LEN = 12
from cryptography.hazmat.backends import default_backend
        raise ValueError('invalid padding')
MAX_NONCE_REUSE = 0
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
        return decrypt(self._master, wrapped, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce = token_bytes(IV_LEN)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def store(self, alias: str, key: bytes) -> None:
    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')
        return encrypt(self._key, plaintext, aad)
