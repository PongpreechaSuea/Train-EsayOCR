# EasyOCR (ฉบับย่อ: train และอ่านป้ายทะเบียนไทย)

ดัดแปลงจาก [JaidedAI/EasyOCR](https://github.com/JaidedAI/EasyOCR) (Apache 2.0) เหลือเฉพาะส่วน train โมเดลอ่านตัวอักษร และส่วนใช้งานภาษาไทย/อังกฤษ

| ตำแหน่ง | หน้าที่ |
|---|---|
| `easyocr/` | library สำหรับใช้งาน (หากรอบข้อความด้วย CRAFT แล้วอ่านตัวอักษร) |
| [`trainer/`](trainer/README.md) | โค้ด train |
| [`trainer/all_data/`](trainer/all_data/README.md) | ข้อมูล train และ validation |
| `requirements.txt`, `setup.py` | ติดตั้ง library |

## ติดตั้ง
```bash
pip install -e .
pip install -U scikit-image python-bidi pandas nltk
```

## เริ่มใช้งาน
คำสั่งทั้งหมดรันจากโฟลเดอร์หลัก ยกเว้นขั้น train

| ขั้น | คำสั่ง |
|---|---|
| 1. train | `cd trainer && python3 saved_models/run_th_plate.py` (ดู [trainer/README.md](trainer/README.md)) |
| 2. export โมเดล | `python3 export_model.py` |
| 3. อ่านรูป | `python3 predict.py plate.jpg` |

## โมเดลมาจากไหน
| โมเดล | ใช้ทำอะไร | ได้มาจาก |
|---|---|---|
| `english_g2.pth` | จุดเริ่มต้นของการ train | ดาวน์โหลดเอง (คำสั่งด้านล่าง) วางใน `trainer/saved_models/` |
| `best_accuracy.pth` | โมเดลอ่านป้ายทะเบียน | **ได้จากการ train** อยู่ใน `trainer/saved_models/th_plate/` |
| `craft_mlt_25k.pth` | หากรอบข้อความในรูป | EasyOCR ดาวน์โหลดเองครั้งแรก ไว้ที่ `~/.EasyOCR/model/` |

โมเดลป้ายทะเบียน `best_accuracy.pth` อยู่ใน git แล้ว (อ่านถูก 57.7% บนรูปสังเคราะห์) clone แล้วรัน `python3 export_model.py` ใช้ได้เลย ส่วน `english_g2.pth` ไม่ได้เก็บใน git คนที่ clone ไปต้องดาวน์โหลด `english_g2.pth` ก่อน train:
```bash
curl -L -o english_g2.zip https://github.com/JaidedAI/EasyOCR/releases/download/v1.3/english_g2.zip
unzip english_g2.zip -d trainer/saved_models && rm english_g2.zip
```
## export โมเดล
```bash
python3 export_model.py
```
นำ `best_accuracy.pth` ไปสร้าง 3 ไฟล์ใน `~/.EasyOCR/`: `model/th_plate.pth`, `user_network/th_plate.yaml`, `user_network/th_plate.py`
**ต้องรันใหม่ทุกครั้งที่ train ใหม่**

## อ่านรูป
```bash
python3 predict.py line.jpg          # รูปที่ตัดมาเหลือบรรทัดเดียว
python3 predict.py car.jpg --full    # รูปเต็ม: หากรอบข้อความก่อนแล้วอ่าน
```
ผลคือข้อความและค่าความมั่นใจ การใช้ `--full` ครั้งแรกจะดาวน์โหลดโมเดลหากรอบข้อความ (CRAFT) ให้เอง

ใช้ในโค้ดของตัวเอง:
```python
import cv2
import easyocr

reader = easyocr.Reader(['th', 'en'], recog_network='th_plate')
print(reader.recognize(cv2.imread('line.jpg', cv2.IMREAD_GRAYSCALE)))  # บรรทัดเดียว
print(reader.readtext('car.jpg'))                                      # รูปเต็ม
```

## ความแม่นปัจจุบัน
อ่านถูกทั้งบรรทัด **57.7%** (173 จาก 300 รูปใน `plate_val/`) จากการ train ถึงรอบ 1,200
- เป็นรูปสังเคราะห์ ยังไม่เคยวัดกับป้ายจริง
- กับรูปที่ตัดเป็นบรรทัดเดียวแล้ว อย่าใช้ `--full` เพราะตัวหากรอบอาจตัดบรรทัดเป็นหลายชิ้นและอ่านผิด
