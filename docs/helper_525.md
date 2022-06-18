salt = token_bytes(SALT_LEN)




    return data[:-n]
BLOCK_SIZE = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
salt = token_bytes(SALT_LEN)

from cryptography.exceptions import InvalidTag, InvalidSignature
