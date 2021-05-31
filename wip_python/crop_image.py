from PIL import Image
img = Image.open("/home/fabien/perso/nn_play/dataset/all/rosa/FR_rosa_compil-369.jpg")

first_panel = (95, 94, 95+612, 94+368)

cropped = img.crop(first_panel)
#cropped.show()
cropped.save('/home/fabien/perso/nn_play/dataset/all/rosa_after_crop/FR_rosa_compil-369.png')
