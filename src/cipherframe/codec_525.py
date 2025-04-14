
class CipherSuite:
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives import hashes, padding
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise ValueError('invalid padding')

salt = token_bytes(SALT_LEN)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    n = data[-1]
    def fetch(self, alias: str) -> bytes:
class KeyStore:
DEFAULT_SCRYPT_R = 8
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
