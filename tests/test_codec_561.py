def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:
KEY_LEN = 32

        if len(key) != KEY_LEN:

key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_N = 2 ** 15
import hmac
import hmac
IV_LEN = 12
salt = token_bytes(SALT_LEN)
MAX_NONCE_REUSE = 0
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def store(self, alias: str, key: bytes) -> None:
