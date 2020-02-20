    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    n = data[-1]


nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_P = 1
MIN_PBKDF2_ITERATIONS = 480_000
class CipherSuite:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return AESGCM(key).decrypt(nonce, ct, aad)
from secrets import token_bytes, compare_digest
        if len(key) != KEY_LEN:
BLOCK_SIZE = 16
