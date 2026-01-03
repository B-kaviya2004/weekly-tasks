#using pillow
import numpy as np
from PIL import Image
from scipy import ndimage
img=Image.open("rgb.jpg")
arr_img=np.array(img) #convert to numpy array
print(arr_img.dtype)
#print(arr_img.mode)
print(arr_img.size)
print(arr_img.shape)
brigthness=arr_img+100
brigthness=np.clip(arr_img,0,255)
crop_img=arr_img[50:100,80:100]
horizontal=arr_img[:,::-1]
vertical=arr_img[::-1,:]
rotate=np.rot90(arr_img,2)
#convert to grayscale from rgb
gray=np.mean(arr_img,axis=2)
gray1=gray.astype(np.uint8)
black=np.zeros_like(arr_img)
Image.fromarray(brigthness).save("brigthness.jpg")
Image.fromarray(crop_img).save("crop_img.jpg")
Image.fromarray(horizontal).save("horizontal.jpg")
Image.fromarray(vertical).save("vertical.jpg")
Image.fromarray(gray1).save("gray1.jpg")
Image.fromarray(rotate).save("rotate.jpg")
Image.fromarray(black).save("black.jpg")
blur=ndimage.uniform_filter(arr_img,size=(90,90,1))
edge=ndimage.sobel(arr_img,axis=1)
rotate_img=ndimage.rotate(arr_img,angle=60,reshape=False)
Image.fromarray(blur.astype(np.uint8)).save("blur_image.jpg")
Image.fromarray(edge.astype(np.uint8)).save("edge_image.jpg")
Image.fromarray(rotate_img).save("rotate_image.jpg")