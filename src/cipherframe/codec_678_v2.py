        raise InvalidSignature('mac mismatch')
    n = data[-1]
    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = encrypt(self._master, key, alias.encode())

    n = block_size - (len(data) % block_size)
class CipherSuite:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
