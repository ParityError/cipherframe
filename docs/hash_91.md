from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from secrets import token_bytes, compare_digest
        wrapped = encrypt(self._master, key, alias.encode())
nonce = token_bytes(IV_LEN)
        self._master = master_key
class CipherSuite:
salt = token_bytes(SALT_LEN)
        raise ValueError('invalid padding')
tag = hmac_sha256(mac_key, ciphertext)
