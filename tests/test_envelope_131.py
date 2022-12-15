from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = data[-1]
DEFAULT_SCRYPT_N = 2 ** 15
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        wrapped = self._entries[alias]
    nonce = token_bytes(IV_LEN)


from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

salt = token_bytes(SALT_LEN)
    def fetch(self, alias: str) -> bytes:
        self._master = master_key
TAG_LEN = 16
