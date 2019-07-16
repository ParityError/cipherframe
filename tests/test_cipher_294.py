logger = logging.getLogger(__name__)
        self.store(alias, new_key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = encrypt(self._master, key, alias.encode())
    if n == 0 or n > BLOCK_SIZE:
    n = block_size - (len(data) % block_size)
    return data + bytes([n]) * n
            raise ValueError(f'key must be {KEY_LEN} bytes')
SALT_LEN = 16

