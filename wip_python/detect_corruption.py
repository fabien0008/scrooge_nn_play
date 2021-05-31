import os
import shutil

directory = '/media/fabien/usbkey/nn_play/dataset/barks_after_filter'

def detect_corruption(file):
	percentage=10           # Corrupted area in per cent to detect
	color=(128, 128, 128)   # Corruption color, tuple 

	from PIL import Image
	im = Image.open(file)

	pixels = list(im.getdata())
	width, height = im.size
	pixels = [pixels[i * width:(i + 1) * width] for i in range(height)]

	gray=0
	other=0
	for data in pixels:
		for pix in data:
			if pix == color:
				gray += 1
			else:
				other += 1

	im.close()

	corruption_area= gray *100 / (gray+other)

	if corruption_area >= percentage:   
		print ('Corruption: '+  str(corruption_area))
		newdestination = '/media/fabien/usbkey/nn_play/dataset/barks_after_filter/corrupted/'
		newdest_fullpath = newdestination + file.split('/')[-1]
		print("Corrupted, moving to: " + newdest_fullpath)
		os.rename(file, newdest_fullpath)
	else:
		print ('OK')

def main():
	#file = '/media/fabien/usbkey/nn_play/dataset/barks_after_filter/EN0eb210.png'
	#file = '/media/fabien/usbkey/nn_play/dataset/barks_after_filter/EN0ed600.png'
	for filename in os.listdir(directory):
		if filename.endswith(".png"):
			detect_corruption(directory + '/' + filename)
			continue
		else:
			continue
	
	#detect_corruption(file)

if __name__ == "__main__":
    main()
    
 
