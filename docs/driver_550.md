
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.backends import default_backend
        raise ValueError('invalid padding')

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data[:-n]
BLOCK_SIZE = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        wrapped = encrypt(self._master, key, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
