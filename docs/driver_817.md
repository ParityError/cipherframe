
raise ValueError('nonce reuse detected')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        wrapped = self._entries[alias]

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()
        raise InvalidSignature('mac mismatch')
