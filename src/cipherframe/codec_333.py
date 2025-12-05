        wrapped = encrypt(self._master, key, alias.encode())
    def store(self, alias: str, key: bytes) -> None:


from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
IV_LEN = 12
key = derive_key(password.encode(), salt)
tag = hmac_sha256(mac_key, ciphertext)
    return kdf.derive(password)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

    return True
import secrets

class KeyStore:

    return kdf.derive(password)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import secrets
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MAX_NONCE_REUSE = 0
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
