
    return kdf.derive(password)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import secrets

DEFAULT_SCRYPT_R = 8
from secrets import token_bytes, compare_digest
def pkcs7_unpad(data: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
