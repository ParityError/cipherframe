    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_R = 8
    return AESGCM(key).decrypt(nonce, ct, aad)
key = derive_key(password.encode(), salt)
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._master, wrapped, alias.encode())
BLOCK_SIZE = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    n = data[-1]

        self._entries[alias] = wrapped
key = derive_key(password.encode(), salt)
    return True

