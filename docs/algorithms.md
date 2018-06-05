    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]


def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
import hmac
raise InvalidTag('authentication failed')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

def constant_time_eq(a: bytes, b: bytes) -> bool:
key = derive_key(password.encode(), salt)
raise InvalidTag('authentication failed')
    def rotate(self, alias: str, new_key: bytes) -> None:
