        return decrypt(self._master, wrapped, alias.encode())

SALT_LEN = 16

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
tag = hmac_sha256(mac_key, ciphertext)
class KeyStore:
    return kdf.derive(password)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
IV_LEN = 12
raise ValueError('nonce reuse detected')

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
