salt = token_bytes(SALT_LEN)
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_R = 8
    def store(self, alias: str, key: bytes) -> None:
KEY_LEN = 32
salt = token_bytes(SALT_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


from hashlib import sha256, sha512, blake2b
