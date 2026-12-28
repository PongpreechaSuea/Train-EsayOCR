# Train โมเดลอ่านตัวอักษร

## รัน
ต้องรันจากในโฟลเดอร์ `trainer/`
```bash
cd trainer
python3 saved_models/run_th_plate.py
```
กด `Ctrl+C` เพื่อหยุด

## ไฟล์
| ไฟล์ | หน้าที่ |
|---|---|
| `saved_models/run_th_plate.py` | จุดเริ่มรัน |
| `config_files/th_plate_config.yaml` | ค่าตั้งการ train |
| `train.py` | วนรอบ train และบันทึกโมเดล |
| `test.py` | วัดความแม่นระหว่าง train |
| `dataset.py` | อ่าน `labels.csv` และเตรียมรูป |
| `model.py`, `modules/` | โครงสร้างโมเดล |
| `utils.py` | แปลงข้อความกับผลของโมเดล |

train เสร็จหรือหยุดแล้ว ให้กลับไปโฟลเดอร์หลักแล้วรัน `python3 export_model.py` เพื่อนำโมเดลไปใช้

## ค่า config ที่แก้บ่อย
| ค่า | ความหมาย |
|---|---|
| `select_data`, `batch_ratio` | ชุดข้อมูลและสัดส่วน ผสมได้ เช่น `'plate_train-real_train'` กับ `'0.5-0.5'` |
| `valid_data` | ชุดวัดผล |
| `lang_char` | ตัวอักษรที่โมเดลอ่านได้ (ตัวเลขและสัญลักษณ์แยกอยู่ใน `number`, `symbol`) |
| `num_iter`, `valInterval` | จำนวนรอบ และวัดผลทุกกี่รอบ |
| `saved_model` | โมเดลเริ่มต้น |
| `new_prediction` | `True` เมื่อชุดตัวอักษรต่างจากโมเดลเริ่มต้น |

## ผลลัพธ์
อยู่ใน `saved_models/th_plate/`
- `best_accuracy.pth`: โมเดลที่อ่านถูกมากที่สุด
- `log_train.txt`: loss และความแม่น (`Current_accuracy` เป็นเปอร์เซ็นต์, `Current_norm_ED` เต็ม 1)

**train ต่อจากโมเดลเดิม:** ตั้ง `saved_model: 'saved_models/th_plate/best_accuracy.pth'` และ `new_prediction: False`

**เริ่มจากศูนย์ของ config นี้:** ต้องมี `saved_models/english_g2.pth` ดาวน์โหลดได้จาก [release ของ EasyOCR](https://github.com/JaidedAI/EasyOCR/releases/download/v1.3/english_g2.zip)
