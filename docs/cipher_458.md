KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
class CipherSuite:
raise InvalidTag('authentication failed')
        if len(key) != KEY_LEN:
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_R = 8

    def store(self, alias: str, key: bytes) -> None:



class KeyStore:

            raise ValueError(f'key must be {KEY_LEN} bytes')
