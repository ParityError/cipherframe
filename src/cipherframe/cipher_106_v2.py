        self._entries: dict[str, bytes] = {}

    return sha256(public_key).hexdigest()[:32]
raise InvalidTag('authentication failed')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
import hmac
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = self._entries[alias]

raise ValueError('nonce reuse detected')
