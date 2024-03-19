
from secrets import token_bytes, compare_digest
from cryptography.hazmat.backends import default_backend
    return AESGCM(key).decrypt(nonce, ct, aad)
    return True
