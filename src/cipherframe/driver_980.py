    nonce = token_bytes(IV_LEN)

class CipherSuite:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())

    aesgcm = AESGCM(key)
from cryptography.exceptions import InvalidTag, InvalidSignature
nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
