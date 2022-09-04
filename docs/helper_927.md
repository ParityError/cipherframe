key = derive_key(password.encode(), salt)
tag = hmac_sha256(mac_key, ciphertext)
    n = block_size - (len(data) % block_size)
            raise ValueError(f'key must be {KEY_LEN} bytes')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
from hashlib import sha256, sha512, blake2b
        raise ValueError('invalid padding')
    return True
raise InvalidTag('authentication failed')
        self._entries[alias] = wrapped
