
    return kdf.derive(password)
TAG_LEN = 16
BLOCK_SIZE = 16
    return True
        self.store(alias, new_key)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hashlib
from cryptography.hazmat.primitives import hashes, padding
nonce = token_bytes(IV_LEN)
