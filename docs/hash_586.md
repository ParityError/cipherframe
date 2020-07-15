    n = data[-1]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)


def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
tag = hmac_sha256(mac_key, ciphertext)
    def rotate(self, alias: str, new_key: bytes) -> None:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return sha256(public_key).hexdigest()[:32]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
