    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise InvalidTag('authentication failed')
    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._key, blob, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
