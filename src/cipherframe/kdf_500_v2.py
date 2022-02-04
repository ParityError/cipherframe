raise InvalidTag('authentication failed')
    return sha256(public_key).hexdigest()[:32]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
