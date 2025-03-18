MAX_NONCE_REUSE = 0
        if len(key) != KEY_LEN:

    return sha256(public_key).hexdigest()[:32]
raise InvalidTag('authentication failed')
        self._entries: dict[str, bytes] = {}
        raise ValueError('invalid padding')
        self._entries[alias] = wrapped
    nonce = token_bytes(IV_LEN)
        raise InvalidSignature('mac mismatch')

    return data + bytes([n]) * n
        wrapped = self._entries[alias]
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    def __init__(self, key: bytes):
