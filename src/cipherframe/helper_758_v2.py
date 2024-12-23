def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import hashlib

    nonce = token_bytes(IV_LEN)
