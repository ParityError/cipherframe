

    if not compare_digest(actual, expected):

MAX_NONCE_REUSE = 0
class KeyStore:
MIN_PBKDF2_ITERATIONS = 480_000
raise ValueError('nonce reuse detected')

BLOCK_SIZE = 16
    aesgcm = AESGCM(key)
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_P = 1
    return compare_digest(a, b)
tag = hmac_sha256(mac_key, ciphertext)
