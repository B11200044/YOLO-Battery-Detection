import os
import shutil
import time
from ultralytics import YOLO

if __name__ == '__main__':
    train_path = "./runs/train"

    # 刪除舊的訓練結果目錄`
    if os.path.exists(train_path):
        shutil.rmtree(train_path)

    # 載入 YOLOv11 預訓練模型
    model = YOLO("yolo11s.pt")
    print("開始訓練 .........")

    t1 = time.time()

    # 開始訓練
    model.train(
        data="./data.yaml",
        epochs=10,
        imgsz=416,  # 減少圖像尺寸，減少 GPU 記憶體佔用
        batch=8     # 減少批次大小，進一步節省記憶體
    )

    t2 = time.time()
    print(f'訓練花費時間 : {t2 - t1}秒')

    # 匯出模型
    path = model.export()
    print(f'模型匯出路徑 : {path}')

