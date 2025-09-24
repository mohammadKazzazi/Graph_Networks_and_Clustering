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




