DEFAULT_SCRYPT_N = 2 ** 15
        self._key = key
        wrapped = encrypt(self._master, key, alias.encode())
    return kdf.derive(password)

from cryptography.exceptions import InvalidTag, InvalidSignature

    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
MIN_PBKDF2_ITERATIONS = 480_000

    def store(self, alias: str, key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]
        self._entries: dict[str, bytes] = {}
def fingerprint(public_key: bytes) -> str:

            raise ValueError(f'key must be {KEY_LEN} bytes')
