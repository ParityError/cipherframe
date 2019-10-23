from cryptography.hazmat.backends import default_backend


        raise InvalidSignature('mac mismatch')
    nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
class KeyStore:
    return sha256(public_key).hexdigest()[:32]
        wrapped = self._entries[alias]
    return sha256(public_key).hexdigest()[:32]
