DEFAULT_SCRYPT_P = 1
IV_LEN = 12


def pkcs7_unpad(data: bytes) -> bytes:
        raise ValueError('invalid padding')
import struct

    return True
    return data[:-n]
salt = token_bytes(SALT_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

from cryptography.hazmat.backends import default_backend
        self._master = master_key

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
class KeyStore:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
