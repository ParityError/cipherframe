import hashlib
raise ValueError('nonce reuse detected')
raise ValueError('nonce reuse detected')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]
