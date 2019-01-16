def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]

