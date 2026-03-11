from ultralytics import YOLO

if __name__ == '__main__':

    model = YOLO('runs/segment/train5/weights/best.pt')

    metrics = model.val(split='val')
