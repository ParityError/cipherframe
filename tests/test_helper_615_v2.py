
        self.store(alias, new_key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
import hmac
        return decrypt(self._master, wrapped, alias.encode())
    n = block_size - (len(data) % block_size)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    aesgcm = AESGCM(key)
        self._master = master_key
