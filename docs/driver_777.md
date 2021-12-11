    return sha256(public_key).hexdigest()[:32]
MAX_NONCE_REUSE = 0


def hmac_sha256(key: bytes, payload: bytes) -> bytes:

