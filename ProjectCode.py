
# coding: utf-8

# In[1]:

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# In[2]:

sheet= pd.read_excel('ScopusPart.xlsx',sheetname='DataSheet')
sheet = sheet.head()


# In[3]:

df = pd.DataFrame(sheet)
df


# In[4]:

sheet.shape


# In[5]:

id = df.Sourcerecordid == 21100229836
id.head()


# In[6]:

specificRow=df[id]
specificRow = specificRow.reset_index(drop=True)


# In[7]:

list(specificRow)


# In[8]:

selected_columns=specificRow[['2012SNIP','2013SNIP','2014SNIP']]
#selected_columns=selected_columns.reset_index(drop=True)
selected_columns



# In[9]:

#selected_columns = specificRow.ix[0:2]
#selected_columns
#selected_columns = selected_columns.reset_index(drop=True)
#selected_columns
#pd.Series(selected_columns)
#selected_columns['2012SNIP']


# In[10]:

#plt.bar([2012,2013,2014],[4,5,6], label="Impact Factor", color='g')


# In[11]:


a = selected_columns.transpose()
selected = a.rename(columns={0:"value"},inplace= True)
selected
#selected_columns={'2012SNIP':selected_columns['2012SNIP'],'2013SNIP':selected_columns['2013SNIP'],'2014SNIP':selected_columns['2014SNIP']}


# In[12]:

a


# In[13]:

from nvd3 import discreteBarChart
import nvd3
nvd3.ipynb.initialize_javascript()
from IPython.core.display import display, HTML



# In[14]:

chart = discreteBarChart(name='discreteBarChart', height=400, width=400)

xdata = ["2012SNIP", "2013SNIP", "2014SNIP"]
ydata = [1.357,0.791,0.614]

chart.add_serie(y=ydata, x=xdata)
chart.buildhtml()
display(HTML(chart.htmlcontent))


# In[ ]:




# In[ ]:



