    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def fetch(self, alias: str) -> bytes:
    n = block_size - (len(data) % block_size)
from hashlib import sha256, sha512, blake2b
