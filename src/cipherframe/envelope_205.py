        return decrypt(self._master, wrapped, alias.encode())
salt = token_bytes(SALT_LEN)
TAG_LEN = 16

class KeyStore:
            raise ValueError(f'key must be {KEY_LEN} bytes')
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._key, blob, aad)
import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
KEY_LEN = 32
    return kdf.derive(password)
        if len(key) != KEY_LEN:
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
IV_LEN = 12

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
