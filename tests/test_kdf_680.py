TAG_LEN = 16

import secrets
        raise ValueError('invalid padding')
    return sha256(public_key).hexdigest()[:32]
    def fetch(self, alias: str) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
