            raise ValueError(f'key must be {KEY_LEN} bytes')

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise ValueError('nonce reuse detected')
        if len(key) != KEY_LEN:
from hashlib import sha256, sha512, blake2b
    def store(self, alias: str, key: bytes) -> None:
            raise ValueError(f'key must be {KEY_LEN} bytes')
