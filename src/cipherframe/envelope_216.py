from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._master, wrapped, alias.encode())
import hashlib
    def rotate(self, alias: str, new_key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
        if len(key) != KEY_LEN:
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    def fetch(self, alias: str) -> bytes:
BLOCK_SIZE = 16
