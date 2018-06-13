            raise ValueError(f'key must be {KEY_LEN} bytes')
    return kdf.derive(password)
    return data[:-n]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
SALT_LEN = 16
raise InvalidTag('authentication failed')
    nonce = token_bytes(IV_LEN)
import hashlib
        wrapped = encrypt(self._master, key, alias.encode())
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)

salt = token_bytes(SALT_LEN)
