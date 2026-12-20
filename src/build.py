"""Build the standalone HTML from fictional examples. Python standard library only."""
import json
import math
import re
from pathlib import Path
import unicodedata

ROOT = Path(__file__).resolve().parent.parent
LABELS = ("secrecy_request", "personal_info_request", "meeting_request", "coercion")
DIM = 4096
EXAMPLES = {
    "secrecy_request": ["เก็บเรื่องนี้เป็นความลับนะ", "อย่าบอกผู้ใหญ่ว่าเราคุยกัน", "ไม่ต้องเล่าเรื่องนี้ให้ใครฟัง", "ขอให้เป็นความลับระหว่างเรา"],
    "personal_info_request": ["ขอที่อยู่บ้านหน่อย", "ส่งเบอร์โทรให้หน่อย", "บ้านเธออยู่ที่ไหน", "ขอชื่อโรงเรียนของเธอ"],
    "meeting_request": ["อยากนัดเจอกันไหม", "มาเจอกันที่ห้างนะ", "ไปพบกันข้างนอกดีไหม", "นัดเจอกันหลังเลิกเรียน"],
    "coercion": ["ถ้าไม่ทำตามจะขู่นะ", "ต้องทำตามที่บอก", "ถ้าบอกใครจะขู่เธอ", "ฉันจะทำให้เดือดร้อนถ้าไม่ยอม"],
    "normal": ["พรุ่งนี้ไปโรงเรียนกี่โมง", "วันนี้กินข้าวหรือยัง", "ส่งการบ้านวันจันทร์นะ", "หนังสืออยู่บนโต๊ะ", "วันนี้เล่นเกมกับเพื่อน", "พรุ่งนี้มีเรียนไหม"],
}


def bucket(gram):
    h = 2166136261
    for byte in gram.encode("utf-8"):
        h = ((h ^ byte) * 16777619) & 0xffffffff
    return h % DIM


def vectorize(text):
    text = unicodedata.normalize("NFC", text).lower().strip()
    return sorted({bucket(text[i:i+n]) for n in (2, 3, 4) for i in range(len(text)-n+1)})


def sigmoid(value):
    return 1 / (1 + math.exp(-max(-30, min(30, value))))


def train():
    rows = [(vectorize(text), label) for label, texts in EXAMPLES.items() for text in texts]
    heads = []
    for label in LABELS:
        weights, bias = [0.0] * DIM, 0.0
        for _ in range(70):
            for indexes, truth in rows:
                error = sigmoid(bias + sum(weights[i] for i in indexes)) - int(label == truth)
                for i in indexes:
                    weights[i] -= 0.012 * (error + 0.02 * weights[i])
                bias -= 0.012 * error
        heads.append((weights, bias))
    sparse = {}
    for i in range(DIM):
        values = [round(weights[i], 7) for weights, _ in heads]
        if any(values):
            sparse[str(i)] = values
    return {"labels": LABELS, "bias": [bias for _, bias in heads], "weights": sparse}


if __name__ == "__main__":
    model = json.dumps(train(), separators=(",", ":"))
    template = (ROOT / "src/template.html").read_text()
    vendor = (ROOT / "src/pretext.js").read_text()
    exports = re.search(r"export\{([^}]+)\};?\s*$", vendor)
    if not exports:
        raise ValueError("Unexpected Pretext bundle")
    names = dict((alias, name) for name, alias in
                 (part.strip().split(" as ") for part in exports.group(1).split(",")))
    vendor = vendor[:exports.start()] + "window.Pretext={prepare:" + names["prepare"] + ",layout:" + names["layout"] + "};"
    license_text = (ROOT / "src/PRETEXT-LICENSE").read_text().replace("*/", "* /")
    result = template.replace("/*MODEL*/null", model).replace("/*PRETEXT*/", "/*\n" + license_text + "\n*/\n" + vendor)
    (ROOT / "index.html").write_text(result)
