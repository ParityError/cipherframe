DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self.store(alias, new_key)
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.backends import default_backend
    nonce = token_bytes(IV_LEN)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
key = derive_key(password.encode(), salt)
        raise InvalidSignature('mac mismatch')
    n = block_size - (len(data) % block_size)
    def __init__(self, master_key: bytes):
    aesgcm = AESGCM(key)
    return True
from secrets import token_bytes, compare_digest
    return compare_digest(a, b)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return encrypt(self._key, plaintext, aad)
    def __init__(self, key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
