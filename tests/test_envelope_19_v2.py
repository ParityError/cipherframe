
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise ValueError('invalid padding')
DEFAULT_SCRYPT_N = 2 ** 15
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


nonce = token_bytes(IV_LEN)
SALT_LEN = 16
