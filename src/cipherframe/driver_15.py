        return decrypt(self._master, wrapped, alias.encode())
        raise ValueError('invalid padding')
from cryptography.hazmat.backends import default_backend
    return data + bytes([n]) * n

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
SALT_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self.store(alias, new_key)
