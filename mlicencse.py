from numpy import random
from random import randint
from time import time

def generateLizenz(seed:int):

    start = time()

    VALID_HEX_CHARS = ["0","1","2","3","4","5","6","7","8","9","A","B","C","D","E","F"]

    chunks = []
    CHUNK_LENGHT = 5
    CHUNK_COUNT = 5

    # print(f"possible variants: {len(VALID_HEX_CHARS) ** (CHUNK_LENGHT * (CHUNK_COUNT-1))}")

    random.seed(seed)
    for chunkIndex in range(CHUNK_COUNT-1):
        chunk = ""
        chunks.append([])
        for _ in range(CHUNK_LENGHT):
            chunk += random.choice(VALID_HEX_CHARS)
        chunks[chunkIndex] = chunk

    sum = 0
    for chunk in chunks:
        sum += int(chunk,16)

    sumHex = format(sum,'X')
    checkSum = sumHex[1:CHUNK_LENGHT+1]

    chunks.append(checkSum)
    return chunks

def dispLizenz(lizenz):
    print("-".join(lizenz))


def split_groups(s: str):
    """
    Docstring für split_groups
    
    :param s: [["xxxxx"],["xxxxx"],["xxxxx"],["xxxxx"],["xxxxx"]]
    :type s: str
    :return: Beschreibung
    :rtype: list[list[str]]
    """
    return [[part] for part in s.split('-') if part != ""]

def verifyLizenz(lizenz:str) -> bool:
    """
    :param lizenz: xxxxx-xxxxx-xxxxx-xxxxx-xxxxx
    :type lizenz: list[str]
    :return: True -> Lizenz valid; False -> Lizenz invalid
    :rtype: bool
    """

    # normalize input (string -> groups) and validate per-character
    lizenz_groups = split_groups(lizenz)
    VALID_HEX_CHARS = ["0","1","2","3","4","5","6","7","8","9","A","B","C","D","E","F"]
    total = 0

    # basic format validation
    if not isinstance(lizenz_groups, list) or len(lizenz_groups) < 5:
        return False

    # validate characters in each group (check each hex digit)
    for group in lizenz_groups:
        if not isinstance(group, list) or len(group) == 0:
            return False
        part = str(group[0]).upper()
        if any(ch not in VALID_HEX_CHARS for ch in part):
            return False

    # compute checksum from first 4 groups
    body = lizenz_groups[0:4]
    checkSum = lizenz_groups[4][0].upper()

    # determine chunk length from first body chunk
    chunk_len = len(body[0][0])

    for chunk in body:
        total += int(chunk[0], 16)

    sumHex = format(total, 'X').upper()
    if len(sumHex) < chunk_len + 1:
        sumHex = sumHex.zfill(chunk_len + 1)

    expected = sumHex[1:1 + chunk_len]
    if expected == checkSum:
        return True

    return False
    
if __name__ == "__main__":
    """for i in range(1):
        lizenz_list = generateLizenz(i)
        print(lizenz_list)
        dispLizenz(lizenz_list)"""
    dispLizenz(generateLizenz(randint(100,999)))
    