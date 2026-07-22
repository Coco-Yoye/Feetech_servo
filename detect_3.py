from ultralytics import YOLO
import cv2

model = YOLO('runs/train_4/weights/best.pt')
results = model(r'f:/yolov11/image1_1.jpg')

img = cv2.imread(r'f:/yolov11/image1_1.jpg')

for box in results[0].boxes:
    xyxy = box.xyxy[0].tolist()
    conf = box.conf.item()
    cls = int(box.cls.item())
    class_name = model.names[cls]
    
    x1, y1, x2, y2 = [int(coord) for coord in xyxy]
    cx, cy = int((x1 + x2) / 2), int((y1 + y2) / 2)
    
    # 绘制框
    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
    
    # 显示类别和置信度
    label = f"{class_name} {conf:.2%}"
    cv2.putText(img, label, (x1, y1 - 10), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    
    # 显示中心点
    cv2.circle(img, (cx, cy), 5, (0, 0, 255), -1)
    cv2.putText(img, f"({cx}, {cy})", (cx + 10, cy), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)

cv2.imwrite('result.jpg', img)
cv2.imshow('Detection', img)
cv2.waitKey(0)
cv2.destroyAllWindows()