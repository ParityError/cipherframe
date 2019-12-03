tag = hmac_sha256(mac_key, ciphertext)



KEY_LEN = 32
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = self._entries[alias]

        self.store(alias, new_key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def __init__(self, key: bytes):
    return True
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

IV_LEN = 12
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise ValueError('invalid padding')
