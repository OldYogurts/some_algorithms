#!/usr/bin/env python3

import numpy as np
import random
import sys
def generate_nodes(node_number,algo):
	node_list = [];
	state = "P"
	len_nodes = int(node_number)
	uid = np.random.default_rng().integers(low = 1 , high = 42 , size = 1)[0]
	for i in range(len_nodes):
		uid += np.random.default_rng().integers(low = 1 , high = 42 , size = 1)[0]
		uid = int(uid);
		node_input = list([uid,state])
		inputs = Node(node_input ,algo)
		node_list.append(inputs);
	
	a = node_list[:]
	random.shuffle(a);
	node_list = a;
	
	return node_list

def die(m):
	print(f"ERROR: {m}");

def check_Uniqe(node_list):
	checker = []
	_None = [checker.append(node_list[i]) if node_list[i] not in checker else None for i in range(len(node_list))]
	if len(node_list) == len(checker):
		
		return True
	else :
		die("No Unique UIDs")
		return False

def Find_start_node(node_list):
	len_nodes = len(node_list);
	start_UID_indx= int(np.random.default_rng().integers(low =0,high=len_nodes,size = 1)[0])
		
	start_NODE = node_list[start_UID_indx].Node_name()
	return start_NODE , start_UID_indx;

		

def Find_leader(s,nodes):
	leader_found = False
	start_idx , msg = s , nodes[s].msg
	steps = [];
	while not leader_found:
		for i in range(len(nodes)):
			idx = start_idx + i
			if idx < len(nodes):
				nodes[idx].receive(msg)
				msg , status = nodes[idx].send()
				
		
			else:
				idx =idx - len(nodes);
				nodes[idx].receive(msg)
				msg ,status = nodes[idx].send()
			leader_found = nodes[idx].declare_Leader()		
			steps.append([msg, nodes[idx].UID, status]);
			if leader_found : break;
	return steps , len(steps)
		
	
			

# I DID IT MAAAA WAAY
class Node(object):
	def __new__ (cls ,node,algo):
		if algo == "LCR":
			return super(Node,cls).__new__(NODE_LCR)
		elif algo == "HS":
			return super(Node,cls).__new__(NODE_HS);
		else :
			die("NO ALGORITHM CHOSSEN")
			raise ValueError
			exit(1)
	def __init__(self,node,algo):
		self.UID = node[0];
		self.state = node[1];
		self.algo = algo
		self.msg = 0
		
	def receive(self,v):
		raise NotImplementedError("CHOOSE ALGORITHM");
	def send(self):
		raise NotImplementedError("CHOOSE ALGORITHM");
	
	def declare_Leader(self):
		return (self.state == "L")
			
	def Node_name(self):
		callname=f'NodeName:{self.UID}, status {self.state}'
		return callname





class NODE_HS(Node):
	def receive(self,v):
		raise NotImplementedError("WORKING ON IT ");
		exit(2)
	def send(self):
		raise NotImplementedError("WORKING ON IT");
		exit(2)
	
class NODE_LCR(Node):
	
	def receive(self,v):
		if  v > self.UID :
			self.msg = v
		elif v == self.UID :
			self.state = "L"
		else: 
			self.msg = self.UID
	def send(self):
		msg = self.msg
		state = self.state

		letter = [msg,state]
		return letter

if __name__ == "__main__":

	import draw

	NUM_NODES = (sys.argv[1])
	#algo = sys.argv[2]
	algo  = "LCR"
	node_list = generate_nodes(NUM_NODES,algo) 
	start_node ,start_idx= Find_start_node(node_list);


	node_states , steps = Find_leader(start_idx,node_list)

	draw.make_graph(node_list,node_states,steps);





#
#print(f'{start_NODE}')
#for i in range(1,len_nodes):
#	idx = start_UID_indx + i
#	if idx >= len_nodes:
#		idx = idx -len_nodes 
#	print("  |  ");
#	print(node_list[idx]);
#

### EASY WAY TO DO IT 
#count = 0;
#v = start_NODE[0];
#
#print(f'{start_NODE} with Starting UID : {v}\n\n');
#run = True
#while run:
#	for i in range(1,len_nodes):
#		idx = start_UID_indx + i
#		if idx >= len_nodes:
#			idx = idx -len_nodes 
#		u = node_list[idx][0];
#		if v < u :
#			print(f"{node_list[idx]}, UID : {u} send-->{u}"); 
#			v = u;
#			
#		elif v == u :
#			node_list[idx][1] = "L";
#			print(f"\n {u} got a {v}\n");
#			print(f"{node_list[idx]} is LEADER !!!!\n");
#			run = False
#			break
#		else :
#			print(f"{node_list[idx]}, UID : {u} send-->{v}");
#
#		print("  |  ");
	
		
#print("KING",max(node_list));
