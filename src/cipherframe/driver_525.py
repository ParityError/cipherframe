from cryptography.exceptions import InvalidTag, InvalidSignature
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, master_key: bytes):
    def __init__(self, master_key: bytes):

raise InvalidTag('authentication failed')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
