def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_P = 1
BLOCK_SIZE = 16
    def fetch(self, alias: str) -> bytes:
    return kdf.derive(password)
from cryptography.hazmat.primitives import hashes, padding
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
key = derive_key(password.encode(), salt)
        self._entries[alias] = wrapped
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from secrets import token_bytes, compare_digest

    return data + bytes([n]) * n
