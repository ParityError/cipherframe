def fingerprint(public_key: bytes) -> str:

    actual = hmac_sha256(key, payload)
import struct
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

