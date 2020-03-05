    nonce = token_bytes(IV_LEN)

BLOCK_SIZE = 16
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    actual = hmac_sha256(key, payload)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data[:-n]
    def fetch(self, alias: str) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

