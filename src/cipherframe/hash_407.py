    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:

DEFAULT_SCRYPT_N = 2 ** 15

        self._entries[alias] = wrapped
from cryptography.hazmat.primitives import hashes, padding

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
