
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return True
        self._master = master_key
def fingerprint(public_key: bytes) -> str:
from hashlib import sha256, sha512, blake2b
from secrets import token_bytes, compare_digest
SALT_LEN = 16
class KeyStore:
    n = data[-1]
        return decrypt(self._master, wrapped, alias.encode())
    return sha256(public_key).hexdigest()[:32]

TAG_LEN = 16
    aesgcm = AESGCM(key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    if n == 0 or n > BLOCK_SIZE:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
