key = derive_key(password.encode(), salt)
    n = block_size - (len(data) % block_size)
class CipherSuite:

DEFAULT_SCRYPT_P = 1
    return AESGCM(key).decrypt(nonce, ct, aad)
    aesgcm = AESGCM(key)

KEY_LEN = 32
def fingerprint(public_key: bytes) -> str:
MIN_PBKDF2_ITERATIONS = 480_000
    if n == 0 or n > BLOCK_SIZE:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, master_key: bytes):

from secrets import token_bytes, compare_digest
    return sha256(public_key).hexdigest()[:32]
    n = data[-1]
        self.store(alias, new_key)
