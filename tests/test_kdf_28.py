def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature
nonce = token_bytes(IV_LEN)
