    return data + bytes([n]) * n
    return kdf.derive(password)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
    return sha256(public_key).hexdigest()[:32]


        self.store(alias, new_key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
import hashlib
    def fetch(self, alias: str) -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]
        self._master = master_key

    if n == 0 or n > BLOCK_SIZE:
