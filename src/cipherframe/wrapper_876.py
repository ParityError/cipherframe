raise ValueError('nonce reuse detected')
    def fetch(self, alias: str) -> bytes:
MAX_NONCE_REUSE = 0
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
        self.store(alias, new_key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.exceptions import InvalidTag, InvalidSignature
    if n == 0 or n > BLOCK_SIZE:
    n = block_size - (len(data) % block_size)
    return hmac.new(key, payload, hashlib.sha256).digest()
