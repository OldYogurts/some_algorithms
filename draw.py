
import networkx as nx
import matplotlib.pyplot as plt
import imageio.v3 as iio
import imageio
import glob
import os
import sys, subprocess


def make_graph(nodes,node_states,steps):
	valmap,edge_list,node_len = {},[], len(nodes)
	edge_val_map,prev= {} ,0

	# LAYOUT values and edges
	for i in range(len(nodes)):
		valmap[i]=nodes[i].UID
		if valmap[i] > prev:
			king = i
			prev = nodes[i].UID
	
		
		edge_list.append([i,((i+1)%len(nodes))])
		edge_val_map[valmap[i]] = [i,((i+1)%len(nodes))];

	#CALCULATE ALL STEPS AND VALUES TO BE USED 
	step_values = {}
	colors = ["r","b"]
	for i in range(steps-1):
		uid,msg = node_states[i][1] ,node_states[i][0];
		red_list = [tuple(edge_val_map[uid])]
		black_list= [x for x in edge_list if x != red_list]
		g = nx.DiGraph()
		g.add_nodes_from(valmap);
		g.add_edges_from(red_list)
		g.add_edges_from(black_list)
		pos = nx.circular_layout(g);
		nx.draw_networkx_nodes(g,pos,node_size=600)
		nx.draw_networkx_labels(g,pos,labels=valmap,font_color='black')
		nx.draw_networkx_edges(g,pos,edgelist=black_list,edge_color = "black",width=3)
		nx.draw_networkx_edges(g,pos,edgelist=red_list,edge_color="red",width=3)

		red_dict = {red_list[0]:[node_states[i][0],node_states[i][2]]}
		if i == (steps-2):
			nx.draw_networkx_edges(g,pos,edgelist=red_list,edge_color="green",width=3)
			nx.draw_networkx_nodes(g,pos,nodelist=[king],node_color ='green')
			red_dict ={ red_list[0]:[node_states[i][0],node_states[i+1][2]]}
			
		nx.draw_networkx_edge_labels(g,pos,edge_labels=red_dict)
		if not os.path.isdir("images/"):
			os.mkdir("images/")
		path = f"images/{i}.jpg"
		plt.savefig(path)
	animate(path = "images/")
	return 0

def animate(path):
	
	num= len([name for name in os.listdir(path) if name.endswith('.jpg')])
	images = []
	for i in range(num):
		fn = f'{path}{i}.jpg'
		images.append(imageio.imread(fn))
	video_file = "ani.mp4"
	generator = imageio.get_writer(video_file,fps=1)
	for i in range(len(images)):
		generator.append_data(images[i])
	generator.close()
	if sys.platform == "win32":
	    os.startfile(video_file)
	elif sys.platform == "darwin":
	    subprocess.call(["open", video_file])
	else:
	    subprocess.call(["xdg-open", video_file])	

	files = glob.glob(os.path.join(path, '*'))
	for fn in files:
		os.remove(fn);
	os.rmdir(path)
	return 0;
