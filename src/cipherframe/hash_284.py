MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._master, wrapped, alias.encode())
SALT_LEN = 16
from cryptography.hazmat.backends import default_backend
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return kdf.derive(password)
DEFAULT_SCRYPT_N = 2 ** 15
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return True
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return kdf.derive(password)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._key = key

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce = token_bytes(IV_LEN)
    return kdf.derive(password)
    return kdf.derive(password)
