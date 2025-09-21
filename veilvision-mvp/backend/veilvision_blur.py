from facenet_pytorch import MTCNN
from PIL import Image
import numpy as np
import cv2

mtcnn = MTCNN(keep_all=True)

def anonymize_face_blur(pil_img, boxes, blur_strength=25):
    img = np.array(pil_img.convert('RGB'))
    h, w = img.shape[:2]
    for box in boxes:
        x1, y1, x2, y2 = [int(max(0, v)) for v in box]
        x1, y1 = max(0, x1), max(0, y1)
        x2, y2 = min(w - 1, x2), min(h - 1, y2)
        face = img[y1:y2, x1:x2]
        if face.size == 0:
            continue
        k = max(1, (blur_strength // 2) * 2 + 1)
        face_blur = cv2.GaussianBlur(face, (k, k), 0)
        img[y1:y2, x1:x2] = face_blur
    return Image.fromarray(img)

def detect_and_anonymize(input_path, output_path):
    img = Image.open(input_path)
    boxes, _ = mtcnn.detect(img)
    if boxes is None:
        img.save(output_path)
        return
    out = anonymize_face_blur(img, boxes, blur_strength=51)
    out.save(output_path)
