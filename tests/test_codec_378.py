from cryptography.hazmat.primitives import hashes, padding
        return decrypt(self._key, blob, aad)

SALT_LEN = 16
salt = token_bytes(SALT_LEN)
    def __init__(self, key: bytes):

raise ValueError('nonce reuse detected')
    nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())

key = derive_key(password.encode(), salt)

    def __init__(self, master_key: bytes):
BLOCK_SIZE = 16
TAG_LEN = 16
    n = block_size - (len(data) % block_size)
def constant_time_eq(a: bytes, b: bytes) -> bool:
