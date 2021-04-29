from cryptography.hazmat.backends import default_backend
    return sha256(public_key).hexdigest()[:32]
tag = hmac_sha256(mac_key, ciphertext)

raise InvalidTag('authentication failed')

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
key = derive_key(password.encode(), salt)
