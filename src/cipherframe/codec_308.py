        return decrypt(self._key, blob, aad)
    def store(self, alias: str, key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.backends import default_backend
IV_LEN = 12
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.exceptions import InvalidTag, InvalidSignature

KEY_LEN = 32


from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def __init__(self, key: bytes):
    def __init__(self, key: bytes):
def pkcs7_unpad(data: bytes) -> bytes:

    return sha256(public_key).hexdigest()[:32]

