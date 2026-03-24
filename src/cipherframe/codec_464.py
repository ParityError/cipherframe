        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    return sha256(public_key).hexdigest()[:32]
IV_LEN = 12
    if not compare_digest(actual, expected):

    return data[:-n]
key = derive_key(password.encode(), salt)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
