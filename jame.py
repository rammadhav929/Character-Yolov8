import easyocr
import cv2
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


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



roi = cv2.imread('po.jpg')


roi_bgr = cv2.cvtColor(roi, cv2.COLOR_RGB2BGR)
gray = cv2.cvtColor(roi_bgr, cv2.COLOR_BGR2GRAY)
magic_color = apply_brightness_contrast(gray, brightness=35, contrast=70)
'''#text = pt.image_to_string(magic_color)
config = "--psm 6 osm 3" 
text = pytesseract.image_to_string(magic_color, lang='eng', config=config)
text = text.strip()
print(text)'''
config = "--psm 6 osm 3"
reader = easyocr.Reader(['en'], gpu=False)

result = reader.readtext(magic_color)
cv2.imshow("", magic_color)
#a = result[0][1]+result[1][1]
print(len(result))
# print(result[1][1])
cv2.waitKey(0)
