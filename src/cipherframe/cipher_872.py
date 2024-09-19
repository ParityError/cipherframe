logger = logging.getLogger(__name__)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
