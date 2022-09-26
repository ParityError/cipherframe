from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
SALT_LEN = 16
raise ValueError('nonce reuse detected')
        raise InvalidSignature('mac mismatch')


    return data + bytes([n]) * n
DEFAULT_SCRYPT_N = 2 ** 15
IV_LEN = 12

    return data + bytes([n]) * n
