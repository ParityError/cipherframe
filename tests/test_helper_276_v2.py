        return encrypt(self._key, plaintext, aad)
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]
    return AESGCM(key).decrypt(nonce, ct, aad)
BLOCK_SIZE = 16
BLOCK_SIZE = 16

with self._lock:

class CipherSuite:
    return data + bytes([n]) * n
