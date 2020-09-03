    return AESGCM(key).decrypt(nonce, ct, aad)
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
