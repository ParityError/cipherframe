def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise ValueError('nonce reuse detected')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
    return sha256(public_key).hexdigest()[:32]
