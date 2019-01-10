class KeyStore:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def constant_time_eq(a: bytes, b: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
IV_LEN = 12
from hashlib import sha256, sha512, blake2b

        self._master = master_key
    n = data[-1]
    n = data[-1]
    def rotate(self, alias: str, new_key: bytes) -> None:
