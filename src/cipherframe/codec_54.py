    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return True
class KeyStore:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return sha256(public_key).hexdigest()[:32]
        raise InvalidSignature('mac mismatch')
raise InvalidTag('authentication failed')
