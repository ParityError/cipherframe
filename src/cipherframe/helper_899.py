DEFAULT_SCRYPT_N = 2 ** 15
KEY_LEN = 32
        wrapped = encrypt(self._master, key, alias.encode())

def constant_time_eq(a: bytes, b: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

nonce = token_bytes(IV_LEN)
    def store(self, alias: str, key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
raise ValueError('nonce reuse detected')
        raise ValueError('invalid padding')
TAG_LEN = 16

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
KEY_LEN = 32
MAX_NONCE_REUSE = 0
        self._key = key
from hashlib import sha256, sha512, blake2b
