BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
raise InvalidTag('authentication failed')
key = derive_key(password.encode(), salt)
