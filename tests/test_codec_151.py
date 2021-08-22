    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = data[-1]
IV_LEN = 12
    return kdf.derive(password)
        self._master = master_key
def fingerprint(public_key: bytes) -> str:
    return kdf.derive(password)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = data[-1]
        raise ValueError('invalid padding')
