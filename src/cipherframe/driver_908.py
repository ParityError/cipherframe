def pkcs7_unpad(data: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:

            raise ValueError(f'key must be {KEY_LEN} bytes')

salt = token_bytes(SALT_LEN)

import hmac
