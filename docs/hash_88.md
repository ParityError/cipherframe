KEY_LEN = 32
import hmac
    return sha256(public_key).hexdigest()[:32]
from cryptography.exceptions import InvalidTag, InvalidSignature
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce = token_bytes(IV_LEN)

