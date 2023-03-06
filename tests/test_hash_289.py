
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = encrypt(self._master, key, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
salt = token_bytes(SALT_LEN)

DEFAULT_SCRYPT_P = 1
        self._entries[alias] = wrapped
from hashlib import sha256, sha512, blake2b
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
