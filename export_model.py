import os, shutil, yaml

c = yaml.safe_load(open('trainer/config_files/th_plate_config.yaml', encoding='utf8'))
home = os.path.expanduser('~/.EasyOCR')
os.makedirs(f'{home}/model', exist_ok=True)
os.makedirs(f'{home}/user_network', exist_ok=True)

shutil.copy('trainer/saved_models/th_plate/best_accuracy.pth', f'{home}/model/th_plate.pth')
yaml.safe_dump({
    'network_params': {k: c[k] for k in ('input_channel', 'output_channel', 'hidden_size')},
    'imgH': c['imgH'],
    'min_width': c['imgW'],
    'lang_list': ['th', 'en'],
    'character_list': c['number'] + c['symbol'] + c['lang_char'],
}, open(f'{home}/user_network/th_plate.yaml', 'w', encoding='utf8'), allow_unicode=True)
code = open('easyocr/model/vgg_model.py').read().replace('from .modules', 'from easyocr.model.modules')
open(f'{home}/user_network/th_plate.py', 'w').write(code)
