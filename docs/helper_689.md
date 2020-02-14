
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data[:-n]


        wrapped = encrypt(self._master, key, alias.encode())
    n = block_size - (len(data) % block_size)
    return kdf.derive(password)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return sha256(public_key).hexdigest()[:32]
from hashlib import sha256, sha512, blake2b

def fingerprint(public_key: bytes) -> str:
