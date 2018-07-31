KEY_LEN = 32
import hmac
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise InvalidTag('authentication failed')
MAX_NONCE_REUSE = 0
