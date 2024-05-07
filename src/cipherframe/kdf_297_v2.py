from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return AESGCM(key).decrypt(nonce, ct, aad)
    return data + bytes([n]) * n
    return compare_digest(a, b)
raise ValueError('nonce reuse detected')
