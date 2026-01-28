from ultralytics import YOLO
import cv2
import easyocr
a = "Snapchat-1188191527.jpg"


def apply_brightness_contrast(input_img, brightness, contrast):

    if brightness != 0:
        if brightness > 0:
            shadow = brightness
            highlight = 255
        else:
            shadow = 0
            highlight = 255 + brightness
        alpha_b = (highlight - shadow)/255
        gamma_b = shadow

        buf = cv2.addWeighted(input_img, alpha_b, input_img, 0, gamma_b)
    else:
        buf = input_img.copy()

    if contrast != 0:
        f = 131*(contrast + 127)/(127*(131-contrast))
        alpha_c = f
        gamma_c = 127*(1-f)

        buf = cv2.addWeighted(buf, alpha_c, buf, 0, gamma_c)

    return buf\



roi = cv2.imread(a)


roi_bgr = cv2.cvtColor(roi, cv2.COLOR_RGB2BGR)
gray = cv2.cvtColor(roi_bgr, cv2.COLOR_BGR2GRAY)
magic_color = apply_brightness_contrast(gray, brightness=35, contrast=70)
'''#text = pt.image_to_string(magic_color)
config = "--psm 6 osm 3" 
text = pytesseract.image_to_string(magic_color, lang='eng', config=config)
text = text.strip()
print(text)'''

reader = easyocr.Reader(['en'], gpu=False)

result1 = reader.readtext(magic_color)
cv2.imshow("", magic_color)
#a = result[0][1]+result[1][1]
# print(len(result))
# print(result[1][1])
print(len(result1))
r=1
if r == 1:
    model_ocr = YOLO("./runs/detect/train10/weights/best.pt")
    result = model_ocr.predict(source=a, conf=0.3,save=True)
    ocr = result[0].names
    box = result[0].boxes
    data_ocr = box.data
    print(data_ocr)
    print("ok")
    n = len(data_ocr)
    # print(n)
    xaxis = []
    class_name = []
    for i in range(0, n):
        x = int(data_ocr[i][2])
        # print(data_ocr[i][2])
        xaxis.append(x)
        y = int(data_ocr[i][5])
        class_name.append(y)
    print(xaxis)
    print("ok2")   
    for i in range(0, n-1):
        for j in range(i+1, n):
            if (xaxis[i] > xaxis[j]):
                t = xaxis[i]
                xaxis[i] = xaxis[j]
                xaxis[j] = t
                t = class_name[i]
                class_name[i] = class_name[j]
                class_name[j] = t
        decode = ""
    print(xaxis)
    print("ok3")
    for i in range(0, n):
        decode = decode+(ocr.get(class_name[i]))
    print(decode)

'''elif len(result1) == 2:
    b = result1[0][1]+result1[1][1]
    print(b) '''
cv2.waitKey(0)
