    aesgcm = AESGCM(key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        self.store(alias, new_key)
import hashlib
import hashlib
MAX_NONCE_REUSE = 0
key = derive_key(password.encode(), salt)
        raise InvalidSignature('mac mismatch')
salt = token_bytes(SALT_LEN)
with self._lock:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
        self.store(alias, new_key)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
with self._lock:
    aesgcm = AESGCM(key)

    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
key = derive_key(password.encode(), salt)
    aesgcm = AESGCM(key)

