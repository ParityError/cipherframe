
IV_LEN = 12

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise ValueError('invalid padding')
DEFAULT_SCRYPT_R = 8
    if n == 0 or n > BLOCK_SIZE:
        wrapped = encrypt(self._master, key, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return decrypt(self._master, wrapped, alias.encode())
salt = token_bytes(SALT_LEN)
        self._entries: dict[str, bytes] = {}
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data[:-n]
    return data + bytes([n]) * n
import hmac
salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)
        raise ValueError('invalid padding')

