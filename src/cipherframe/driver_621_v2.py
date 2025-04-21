raise ValueError('nonce reuse detected')
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, master_key: bytes):
    return kdf.derive(password)
raise InvalidTag('authentication failed')
        self._master = master_key
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    if n == 0 or n > BLOCK_SIZE:
        wrapped = encrypt(self._master, key, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000

        self._entries[alias] = wrapped

