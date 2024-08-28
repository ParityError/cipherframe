    return sha256(public_key).hexdigest()[:32]



        wrapped = encrypt(self._master, key, alias.encode())
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
TAG_LEN = 16
import hashlib
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return True
    return True
TAG_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
