def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
key = derive_key(password.encode(), salt)


    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import secrets
MAX_NONCE_REUSE = 0
salt = token_bytes(SALT_LEN)
