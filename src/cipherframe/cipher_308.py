from cryptography.exceptions import InvalidTag, InvalidSignature


from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

BLOCK_SIZE = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
