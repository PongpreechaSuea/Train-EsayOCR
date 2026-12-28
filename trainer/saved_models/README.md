# โมเดลและผลการ train

| ไฟล์ | คืออะไร |
|---|---|
| `run_th_plate.py` | สคริปต์เริ่ม train (รันจาก `trainer/`: `python3 saved_models/run_th_plate.py`) |
| `english_g2.pth` | โมเดลตั้งต้นจาก EasyOCR ใช้ fine-tune |
| `th_plate/` | ผลการ train ป้ายทะเบียน |

## ใน `th_plate/`

| ไฟล์ | คืออะไร |
|---|---|
| `best_accuracy.pth` | โมเดลที่อ่านถูกทั้งบรรทัดได้มากที่สุด **ใช้ตัวนี้** |
| `best_norm_ED.pth` | โมเดลที่ใกล้เคียงระดับตัวอักษรมากที่สุด |
| `iter_10000.pth` ฯลฯ | บันทึกทุก 10,000 รอบ (จะมีเมื่อ train ถึง) |
| `log_train.txt` | loss และความแม่นทุกครั้งที่วัดผล |
| `log_dataset.txt` | ชุดข้อมูลและจำนวนรูปที่ใช้ |
| `opt.txt` | ค่า config ที่ใช้รัน |
| `console.log` | ข้อความบนจอ มีเฉพาะตอนรันแบบ `\| tee` หรือ `>` และอาจเป็นของรอบก่อน |

ดูความแม่นล่าสุด (รันจาก `trainer/`):
```bash
grep -A2 '^\[' saved_models/th_plate/log_train.txt | tail -3
```

## ข้อควรระวัง
- การ train ใหม่จะ**เขียนทับ** `best_*.pth` ถ้าอยากเก็บ ให้ copy ออกไปหรือเปลี่ยน `experiment_name` ก่อน
- ใน git มีเฉพาะ `th_plate/best_accuracy.pth` ไฟล์อื่นในโฟลเดอร์ย่อยและ `english_g2.pth` ไม่ได้เก็บ
