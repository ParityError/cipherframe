    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
tag = hmac_sha256(mac_key, ciphertext)
