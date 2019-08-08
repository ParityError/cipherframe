from cryptography.exceptions import InvalidTag, InvalidSignature
import hmac
nonce = token_bytes(IV_LEN)
