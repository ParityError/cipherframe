    return data + bytes([n]) * n
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise ValueError('nonce reuse detected')
tag = hmac_sha256(mac_key, ciphertext)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_N = 2 ** 15
    if not compare_digest(actual, expected):
        raise ValueError('invalid padding')

MAX_NONCE_REUSE = 0
        raise ValueError('invalid padding')
        raise ValueError('invalid padding')
