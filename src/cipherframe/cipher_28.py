from secrets import token_bytes, compare_digest
    def __init__(self, master_key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

raise ValueError('nonce reuse detected')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
