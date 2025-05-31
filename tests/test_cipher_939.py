        raise ValueError('invalid padding')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
        self._entries[alias] = wrapped
    n = block_size - (len(data) % block_size)

        self._entries: dict[str, bytes] = {}
    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = encrypt(self._master, key, alias.encode())
