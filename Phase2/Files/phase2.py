#!/usr/bin/env python
# coding: utf-8

# In[171]:


import random
import math
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
import networkx.algorithms.community as nx_comm


# In[ ]:


#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import matplotlib.pyplot as plt
import random as rd
import scipy as scp
from numpy import linalg as LA
from sklearn.datasets import fetch_california_housing
from sklearn.cluster import KMeans
import networkx as nx
import random


# In[25]:


#Q1
G = nx.watts_strogatz_graph(n = 10000, k = 400, p = 0)


# In[26]:


#Q2
G = nx.watts_strogatz_graph(n = 1000, k = 50, p = 0)
c_0 = nx.average_shortest_path_length(G)
l_0 = nx.average_clustering(G)


# In[ ]:





# In[ ]:





# In[27]:


P = np.geomspace(1e-6,1, num=40)
P = np.logspace(-6,0,num=40)
aspl = []
ac = []
for p in P:
    G = nx.watts_strogatz_graph(n = 1000, k = 50, p = p)
    aspl.append(nx.average_shortest_path_length(G)/c_0)
    ac.append(nx.average_clustering(G)/l_0)
plt.semilogx(P,aspl,'.')
plt.semilogx(P,ac,'.')
plt.legend(["L/L0","C/C0"])


# In[67]:


#Q3
x = 0
for i in P:
    if(ac[np.where(P == i)[0][0]]-aspl[np.where(P == i)[0][0]]>ac[int(x)]-aspl[int(x)]):
        x=np.where(P == i)[0][0]
        
p0 = P[int(x)]


# In[69]:


p0


# In[87]:


G = nx.watts_strogatz_graph(n = 1000, k = 50, p = 0)
p = dict(nx.shortest_path_length(G))
test = True
for i in range(1000):
    if(p[0][i]>6):
        test = False
        break
G1 = nx.watts_strogatz_graph(n = 1000, k = 50, p = 0.01)
p1 = dict(nx.shortest_path_length(G1))
test1 = True
for i in range(1000):
    if(p1[0][i]>6):
        test1 = False
test,test1


# In[2]:


#Q4

data = []

for i in range(2000):
    for j in range(40):
        data.append(i)
    
A = np.zeros((2000,2000))

for i in range(40000):
    x = random.choice(data)
    data.remove(x)
    y = random.choice(data)
    data.remove(y)
    A[x,y]+=1
    A[y,x]+=1
x=0
for i in range(2000):
    for j in range(i+1,2000):
        if(A[i,j]==1):
            x+=1
p = x/40000


# In[3]:


p


# In[7]:


#Q5
sequence = nx.random_powerlaw_tree_sequence(100, tries=5000)


# In[16]:


z = [2,3,4,5,6,4,5,6,4,5,4,3,1,2,6,7,4,5,3,4,3,5,2,1,6]
G = nx.expected_degree_graph(z)


# In[22]:


data = np.zeros(25)
for i in range(100):
    G = nx.expected_degree_graph(z)
    for i in range(25):
        data[i] += G.degree[i]
d_prime =[i/100 for i in data]


# In[24]:


d_prime


# In[ ]:





# # Problem 7

# we use networkx to make the gragh and after that we use networkx.algorithms.community for make the partition between the nodes

# In[119]:


#make the said matrix 

A = nx.Graph()

A.add_edge(0,2)
A.add_edge(0,3)
A.add_edge(0,4)
A.add_edge(0,5)
A.add_edge(1,2)
A.add_edge(1,4)
A.add_edge(1,7)
A.add_edge(2,4)
A.add_edge(2,5)
A.add_edge(2,6)
A.add_edge(3,7)
A.add_edge(4,10)
A.add_edge(5,7)
A.add_edge(5,11)
A.add_edge(6,7)
A.add_edge(6,11)
A.add_edge(8,9)
A.add_edge(8,10)
A.add_edge(8,11)
A.add_edge(8,14)
A.add_edge(8,15)
A.add_edge(9,12)
A.add_edge(9,14)
A.add_edge(10,11)
A.add_edge(10,12)
A.add_edge(10,13)
A.add_edge(10,14)
A.add_edge(11,13)



pos = nx.spring_layout(A)       # find position of nodes
nx.draw(A,pos, with_labels = True,font_color="white")


# first we should make any function that help us in each step of implementing louvian algorithm and then we start to make partitions and find new gragh

# In[54]:


#now we should find all neighbours of each node and make clusters of each node

clusters = {}
neighbours = []
    
for i in range(A.number_of_nodes()):
    clusters[i] = i
    neighbours.append([n for n in A[0]])


# In[55]:


#now we shoul calculate the Q between i,j
def QiAndj (i,j,A,Cluster) : 
    m = A.number_of_edges()
    A_ij = A.number_of_edges(i,j)
    k_i = len([n for n in A.neighbors(i)])
    k_j = len([n for n in A.neighbors(j)])
    if Cluster[i] == Cluster[j] :
        return (A_ij - (k_i*k_j)/(2*m))/(2*m)
    else :
        return 0
    


# In[56]:


def Q_cal(A,Cluster) : 
    ans = 0 
    for i in range(A.number_of_nodes()) : 
        for j in range(i+1, A.number_of_nodes()) :
            ans += QiAndj(i,j,A,Cluster)
    return ans


# In[157]:


#now we can make louvian algorithm 
def louvian(A,Clusters): 
    ans = Clusters.copy()
    
    for i in range(A.number_of_nodes()):
        temp_j = -1
        temp_Q = [] # make our deltaQ's
        temp_neighbor = [n for n in A.neighbors(i)]
        temp_A = - np.inf
        
        
        for j in temp_neighbor : 
            temp_clusters = ans.copy()
            temp_clusters[i] = temp_clusters[j]
            a = Q_cal(A,temp_clusters)
            temp_Q.append(a)
            if a > temp_A:

                temp_A = a
                temp_j = j
        
        
        if max(temp_Q)>0 : #if max of delta Q's are grater than 0 , we can move node i into cluster node j
            ans[i] = ans[temp_j]
            
            
    return ans

clusters1 = louvian(A,clusters)


# In[127]:


def self_edge(A,Clusters,number):
    k= []
    for i in range(A.number_of_nodes()) :
        if Clusters[i] == number:
            k.append(i)
    ans = 0 
    for i in k:
        for j in k:
            ans += A.number_of_edges(i,j)

                
    return ans/2
                 


# In[128]:


def betweenTwoCluster(A,Clusters,a,b):
    ka= []
    for i in range(A.number_of_nodes()) :
        if Clusters[i] == a:
            ka.append(i)
            
    kb= []
    for i in range(A.number_of_nodes()) :
        if Clusters[i] == b:
            kb.append(i)
    ans = 0 
    for i in ka:
        for j in kb:
            ans += A.number_of_edges(i,j)

                
    return ans


# In[129]:


def second_step(A,Clusters):
    temp_A = nx.to_numpy_array(A)
    uclusters = np.unique(list(Clusters.values()))
    graph_ans = np.zeros([len(uclusters),len(uclusters)])
    clusters_ans = {}
    
    for i,c in enumerate(uclusters):
        graph_ans[i,i] = self_edge(A,Clusters,c)
        
        clusters_ans[i] = c
        
    for i,c1 in enumerate(uclusters):
        for j,c2 in enumerate(uclusters):
            if j > i :
                graph_ans[i,j]=graph_ans[j,i] = betweenTwoCluster(A,Clusters,c1,c2)
                
    ans = nx.from_numpy_array(graph_ans)
    
    return ans , clusters_ans


# In[154]:


A2 , clusters2 = second_step(A,clusters1)


# In[197]:


def plot_Super_graph(mat,clusters):

    edge_labels = {}
    
    Graph = nx.Graph()

    for i in range(len(mat)):
        Graph.add_node(i)
        
    for i in range(len(mat)):
        for j in range(i+1):
            if(mat[i, j] >= 1):
                Graph.add_edge(i , j)
                edge_labels[(i,j)] = str(int(mat[i, j]))    
    
    nx.draw(Graph,pos,with_labels = True,font_color="white")
    nx.draw_networkx_edge_labels(Graph, pos,edge_labels=edge_labels,font_color='red')
    
    for e in Graph.edges(data=True):
        if e[0] == e[1]:
            print(f"the self-edge of node {e[0]} = ",int(mat[e[0], e[0]]))


# In[198]:


plot_Super_graph(nx.to_numpy_array(A2),clusters2)


# In[199]:


# now we make this story 4 times again

clusters3 = louvian(A2,clusters2)


# In[200]:


A3 , clusters4 = second_step(A2,clusters3)


# In[201]:


plot_Super_graph(nx.to_numpy_array(A3) ,clusters4)


# In[189]:


#as wee see , this is last model we can see and in next iterators, output is like this 

