#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns


# In[2]:


df=pd.read_csv('March_1_31h_to_20th_April_daily_transactions.csv', low_memory=False)


# In[3]:


df2=pd.read_csv('20260422061717-ADMIN REPORT.csv', low_memory=False)


# In[4]:


df.columns


# In[5]:


df2.columns


# In[6]:


df2.columns = df2.columns.str.replace(" ", "_")


# In[7]:


df2.columns


# In[8]:


if 'business_short_code' not in df.columns:
    df['business_short_code'] = 0


# In[9]:


if 'business_short_code' in df.columns:
    cols = ['business_short_code'] + [c for c in df.columns if c != 'business_short_code']
    df = df[cols]


# In[10]:


df.columns


# In[11]:


duplicates = df.columns[df.columns.duplicated()]
print("Duplicate columns:", duplicates.tolist())


# In[12]:


df = df.loc[:, ~df.columns.duplicated()]


# In[13]:


df.columns


# In[14]:


df.columns=df.columns.str.lower()


# In[15]:


df.columns


# In[16]:


duplicates = df.columns[df.columns.duplicated()]
print("Duplicate columns:", duplicates.tolist())


# In[17]:


df = df.loc[:, ~df.columns.duplicated()]


# In[18]:


df.columns


# In[19]:


df2.columns


# In[20]:


df2.columns=df2.columns.str.lower()


# In[21]:


df2.columns


# In[22]:


df.columns


# In[23]:


df2 = df2[df.columns]


# In[24]:


df = pd.concat([df, df2], ignore_index=True)


# In[25]:


df.head()


# In[26]:


df.tail()


# In[27]:


print("Total rows:", len(df))


# In[28]:


print("Rows in April database.csv:", len(df))
print("Rows in 20260406082910-ADMIN REPORT.csv:", len(df2))


# In[ ]:


df.duplicated().sum()


# In[ ]:


df = df.drop_duplicates()


# In[ ]:


print("Rows March_1_31h_to_21th_April_daily_transactions .csv:", len(df))
print("Rows in 20260406082910-ADMIN REPORT.csv:", len(df2))


# In[ ]:


print("Total rows:", len(df))


# In[ ]:


df.to_csv('March_1_31h_to_21th_April_daily_transactions.csv', index=False)


# In[ ]:


df.tail(100)


# In[ ]:


df.tail(10)


# In[ ]:




