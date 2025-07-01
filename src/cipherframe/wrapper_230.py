from cryptography.hazmat.backends import default_backend

        self._master = master_key
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.exceptions import InvalidTag, InvalidSignature
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_N = 2 ** 15
