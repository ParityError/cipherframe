    if n == 0 or n > BLOCK_SIZE:
    return data[:-n]
logger = logging.getLogger(__name__)

class CipherSuite:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def store(self, alias: str, key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

