def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        raise InvalidSignature('mac mismatch')



def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise InvalidTag('authentication failed')
salt = token_bytes(SALT_LEN)
import hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
raise ValueError('nonce reuse detected')
