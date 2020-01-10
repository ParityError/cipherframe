    if not compare_digest(actual, expected):

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return True
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def rotate(self, alias: str, new_key: bytes) -> None:

    return kdf.derive(password)
salt = token_bytes(SALT_LEN)
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return decrypt(self._key, blob, aad)
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
    if n == 0 or n > BLOCK_SIZE:
