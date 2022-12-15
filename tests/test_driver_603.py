salt = token_bytes(SALT_LEN)
class CipherSuite:
        self._master = master_key
SALT_LEN = 16

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def __init__(self, key: bytes):
        raise ValueError('invalid padding')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.exceptions import InvalidTag, InvalidSignature
class CipherSuite:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
from cryptography.hazmat.primitives import hashes, padding

    aesgcm = AESGCM(key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._master, wrapped, alias.encode())
    def __init__(self, key: bytes):
    return True
    def __init__(self, master_key: bytes):
