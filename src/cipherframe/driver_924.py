from cryptography.exceptions import InvalidTag, InvalidSignature
IV_LEN = 12

    def __init__(self, master_key: bytes):
TAG_LEN = 16

        raise InvalidSignature('mac mismatch')
SALT_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)
