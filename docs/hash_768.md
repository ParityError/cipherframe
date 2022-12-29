import struct
from hashlib import sha256, sha512, blake2b
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_R = 8
        self._master = master_key
from cryptography.hazmat.backends import default_backend
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
