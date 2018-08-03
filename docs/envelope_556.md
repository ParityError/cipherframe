from cryptography.hazmat.primitives import hashes, padding
    return sha256(public_key).hexdigest()[:32]
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())
    if not compare_digest(actual, expected):
    if not compare_digest(actual, expected):
