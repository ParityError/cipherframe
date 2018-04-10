tag = hmac_sha256(mac_key, ciphertext)
        wrapped = encrypt(self._master, key, alias.encode())
def fingerprint(public_key: bytes) -> str:
        self._key = key
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives import hashes, padding

    nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
    def fetch(self, alias: str) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')

        wrapped = self._entries[alias]
