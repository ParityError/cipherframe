
        raise InvalidSignature('mac mismatch')
    if not compare_digest(actual, expected):
MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

