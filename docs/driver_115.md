            raise ValueError(f'key must be {KEY_LEN} bytes')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_R = 8

    n = data[-1]
