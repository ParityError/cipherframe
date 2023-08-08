nonce = token_bytes(IV_LEN)
        self._entries[alias] = wrapped
        wrapped = encrypt(self._master, key, alias.encode())
    n = block_size - (len(data) % block_size)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        raise ValueError('invalid padding')
    return AESGCM(key).decrypt(nonce, ct, aad)
SALT_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]
from cryptography.hazmat.backends import default_backend
    return kdf.derive(password)

