"""python3 predict.py <image>          image already cropped to one line
python3 predict.py <image> --full   full photo: find text boxes first"""
import sys
import cv2
import easyocr

if len(sys.argv) < 2:
    sys.exit(__doc__)
path, full = sys.argv[1], '--full' in sys.argv[2:]
img = cv2.imread(path)
if img is None:
    sys.exit(f'cannot read image: {path}')
reader = easyocr.Reader(['th', 'en'], recog_network='th_plate', detector=full, verbose=False)
result = reader.readtext(img) if full else reader.recognize(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
for _, text, conf in result:
    print(f'{text}\t{conf:.2f}')
