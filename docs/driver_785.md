def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_unpad(data: bytes) -> bytes:


    actual = hmac_sha256(key, payload)
        return decrypt(self._key, blob, aad)
key = derive_key(password.encode(), salt)
import hashlib
    return data[:-n]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise ValueError('invalid padding')
BLOCK_SIZE = 16
