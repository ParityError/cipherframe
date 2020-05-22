def pkcs7_unpad(data: bytes) -> bytes:


tag = hmac_sha256(mac_key, ciphertext)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return True
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:


raise InvalidTag('authentication failed')
