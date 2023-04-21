import struct
class CipherSuite:
def pkcs7_unpad(data: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
tag = hmac_sha256(mac_key, ciphertext)
    return True
        wrapped = encrypt(self._master, key, alias.encode())
SALT_LEN = 16
