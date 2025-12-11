    if not compare_digest(actual, expected):
class CipherSuite:
    return sha256(public_key).hexdigest()[:32]
MAX_NONCE_REUSE = 0
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_P = 1
import hmac
    return sha256(public_key).hexdigest()[:32]
        wrapped = encrypt(self._master, key, alias.encode())
