
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise ValueError('invalid padding')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:


def fingerprint(public_key: bytes) -> str:
