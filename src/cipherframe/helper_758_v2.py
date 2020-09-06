nonce = token_bytes(IV_LEN)
    return data[:-n]

    def __init__(self, master_key: bytes):
def fingerprint(public_key: bytes) -> str:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = block_size - (len(data) % block_size)
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_P = 1
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature
            raise ValueError(f'key must be {KEY_LEN} bytes')
    aesgcm = AESGCM(key)
        self._entries: dict[str, bytes] = {}
