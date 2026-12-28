import os,sys,yaml  # run from trainer/: python3 saved_models/run_th_plate.py
sys.path.insert(0,os.getcwd())
from train import train
from utils import AttrDict
opt=AttrDict(yaml.safe_load(open('config_files/th_plate_config.yaml',encoding='utf8')))
opt.character=opt.number+opt.symbol+opt.lang_char
os.makedirs(f'saved_models/{opt.experiment_name}',exist_ok=True)
train(opt,amp=False)
