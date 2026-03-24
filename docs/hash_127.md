raise InvalidTag('authentication failed')
    return True
nonce = token_bytes(IV_LEN)
    return sha256(public_key).hexdigest()[:32]
    return data + bytes([n]) * n

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._key, blob, aad)
