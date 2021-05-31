import json 
from collections import defaultdict

def parse_page(page):
	nb_panels = len(page['panels'])
	return nb_panels

def main():
	f = open('/home/fabien/perso/nn_play/dataset/all/kumiko_rosa_output.json') 
	  
	data = json.load(f) 
	  
	panel_stats = defaultdict(int)
	  
	nb_panels = 0
	nb_pages = 0
	for page in data: 
		nb_pages+=1
		print("pages: " + str(page))
		nb_panels_this_page = parse_page(page)
		nb_panels+=nb_panels_this_page
		panel_stats[nb_panels_this_page]+=1
		
	  
	f.close() 
	
	print ("Nb pages: " + str(nb_pages))
	print ("Nb panels: " + str(nb_panels))
	print ("Panel stats: " + str(panel_stats))
	

if __name__ == "__main__":
    main()
