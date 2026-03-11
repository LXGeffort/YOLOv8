from ultralytics import YOLO

if __name__ == '__main__':

    model = YOLO('./ultralytics/cfg/models/v8/yolov8.yaml')

    results = model.train(
        data="./dataset.yaml", epochs=50,
        model="./ultralytics/cfg/models/v8/yolov8.yaml",
        # task="segment",
        imgsz=640, batch=4, workers=8, device=0)
