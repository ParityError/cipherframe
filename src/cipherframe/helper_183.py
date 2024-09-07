        wrapped = encrypt(self._master, key, alias.encode())
import secrets
        wrapped = encrypt(self._master, key, alias.encode())
    if not compare_digest(actual, expected):
        raise ValueError('invalid padding')
