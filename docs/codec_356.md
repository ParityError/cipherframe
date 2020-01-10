from cryptography.hazmat.backends import default_backend
IV_LEN = 12
    actual = hmac_sha256(key, payload)
    return AESGCM(key).decrypt(nonce, ct, aad)

class CipherSuite:
    return AESGCM(key).decrypt(nonce, ct, aad)

DEFAULT_SCRYPT_R = 8
