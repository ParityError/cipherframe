    def __init__(self, master_key: bytes):
    n = block_size - (len(data) % block_size)
    return data + bytes([n]) * n
tag = hmac_sha256(mac_key, ciphertext)
