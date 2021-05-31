import json 
from PIL import Image
from PIL import ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES = True
import hashlib

ALL_JPEGS_BASE_PATH = '/home/fabien/perso/nn_play/dataset/all'
#AFTER_CROP_BASE_PATH = '/mnt/nn_play/dataset/rosa_after_crop'
#AFTER_CROP_BASE_PATH = '/media/fabien/64GB/perso/nn_play/dataset/barks_after_crop'
AFTER_FILTER_AND_RESIZE_BASE_PATH = '/media/fabien/usbkey/nn_play/dataset/rosa_after_filter'
AFTER_FILTER_AND_RESIZE_BASE_PATH = '/media/fabien/64GB/perso/nn_play/dataset/barks_after_filter'
RESIZE_WIDTH = int(1296/2)
RESIZE_HEIGHT = int(2014/2)


def reduce_filename(original_file_name):
	print(original_file_name)
	original_basepath = '/'.join(original_file_name.split('/')[:-1])
	print(original_file_name.split('/')[-1])
	extension = original_file_name.split('/')[-1].split('.')[-1]
	print(extension)
	prefix = original_file_name.split('/')[-1][:2]
	
	tohash = ''.join(original_file_name.split('/')[-1][3:].split('.')[:-1])
	asciiencoded = tohash.encode("ascii","ignore")
	hasher = hashlib.md5(asciiencoded)
	hashtoreturn = hasher.hexdigest()[:6]
	toreturn = original_basepath + '/' + prefix + hashtoreturn + '.' + extension
	#print(toreturn)
	return toreturn
	#exit()

def resize_it(page):
	file_name = page['filename']
	file_fullpath = ALL_JPEGS_BASE_PATH + '/' + file_name
	img = Image.open(file_fullpath)
	resized = img.resize((RESIZE_WIDTH, RESIZE_HEIGHT))#, resample=Image.BICUBIC)
	reduced_filename = reduce_filename(AFTER_FILTER_AND_RESIZE_BASE_PATH + '/' + file_name.split('/')[1].split('.')[0] + '.png')
	print("Will save to: " + reduced_filename)
	resized.save(reduced_filename)
	resized.close()
	img.close()

def crop_it(page):
	file_name = page['filename']
	file_fullpath = ALL_JPEGS_BASE_PATH + '/' + file_name
	img = Image.open(file_fullpath)
	for i, panel in enumerate(page['panels']):
		panel = (panel[0], panel[1], panel[0]+panel[2], panel[1]+panel[3])
		cropped = img.crop(panel)
		#print(AFTER_CROP_BASE_PATH + '/' + file_name.split('.')[0] + '_' + str(i) + '.png')
		reduced_filename = reduce_filename(AFTER_CROP_BASE_PATH + '/' + file_name.split('/')[1].split('.')[0] + '_' + str(i) + '.png')
		print("Will save to: " + reduced_filename)
		cropped.save(reduced_filename)
		cropped.close()
	img.close()
	

def parse_page(page):
	nb_panels = len(page['panels'])
	print("info page: " + str(page))
	#crop_it(page)
	if(len(page['panels'])>3):
		resize_it(page)
	return nb_panels

def main():
	f = open('/home/fabien/perso/nn_play/dataset/all/kumiko_rosa_output.json') 
	#f = open('/home/fabien/perso/nn_play/dataset/all/kumiko_barks_output.json') 
	  
	data = json.load(f) 
	  
	nb_panels = 0
	nb_pages = 0
	for page in data: 
		nb_pages+=1
		print("pages: " + str(page))
		nb_panels_this_page = parse_page(page)
		nb_panels+=nb_panels_this_page
		#exit()
	  
	f.close() 
	
	print ("Nb pages: " + str(nb_pages))
	print ("Nb panels: " + str(nb_panels))
	

if __name__ == "__main__":
    main()
