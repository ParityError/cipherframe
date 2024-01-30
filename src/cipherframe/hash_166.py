    def fetch(self, alias: str) -> bytes:
nonce = token_bytes(IV_LEN)
    return True
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MIN_PBKDF2_ITERATIONS = 480_000
    return data + bytes([n]) * n
    return data[:-n]
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives import hashes, padding
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return decrypt(self._master, wrapped, alias.encode())



def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
TAG_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
