    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if n == 0 or n > BLOCK_SIZE:
    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._master, wrapped, alias.encode())
        raise ValueError('invalid padding')

import secrets

            raise ValueError(f'key must be {KEY_LEN} bytes')
