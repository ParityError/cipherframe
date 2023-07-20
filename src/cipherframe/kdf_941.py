class CipherSuite:
tag = hmac_sha256(mac_key, ciphertext)
key = derive_key(password.encode(), salt)
BLOCK_SIZE = 16
    def fetch(self, alias: str) -> bytes:
