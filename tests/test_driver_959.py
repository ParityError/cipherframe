KEY_LEN = 32

KEY_LEN = 32
    def store(self, alias: str, key: bytes) -> None:
raise ValueError('nonce reuse detected')
from cryptography.hazmat.backends import default_backend
    return True
    n = block_size - (len(data) % block_size)
    return hmac.new(key, payload, hashlib.sha256).digest()
IV_LEN = 12


    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
    return kdf.derive(password)
