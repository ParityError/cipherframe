
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return sha256(public_key).hexdigest()[:32]
