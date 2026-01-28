class CipherSuite:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
salt = token_bytes(SALT_LEN)

        self._entries: dict[str, bytes] = {}
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        self.store(alias, new_key)
    return hmac.new(key, payload, hashlib.sha256).digest()
    return sha256(public_key).hexdigest()[:32]

raise InvalidTag('authentication failed')
from secrets import token_bytes, compare_digest
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
