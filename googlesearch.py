import pandas as pd
import plotly.express  as px 
import matplotlib.pyplot as plt
import seaborn as sns 
from pytrends.request import TrendReq
pytrends= TrendReq(hl='en=US',tz= 360)
keyword = "Youtube"
pytrends.build_payload([keyword],cat=0,timeframe='today 12-m',geo='',gprop='')
region_data=pytrends.interest_by_region()
region_data=region_data.sort_values(by= keyword,ascending=False).head(15)
plt.figure(figsize  =(10,6))
sns.barplot(x=region_data[keyword],y=region_data.index,palette="Blues_d")
plt.title(f"Top Countries Searching '{keyword}' ")
plt.xlabel("Date")
plt.ylabel("interest")
plt.show()
region_data=region_data.reset_index()
fig=px.choropleth(region_data,
                  locations='geoName',
                  locationmode='country names',
                  color= keyword,
                  title=f"Search Interest For '{keyword}' By Country",
                  color_continuous_scale='Blues')
fig.show()
time_df = pytrends.interest_over_time()
plt.figure(figsize=(12,6))
plt.plot(time_df.index,time_df[keyword],marker='o',color='purple')
plt.title(f"Search Interst Over Time '{keyword}' ")
plt.xlabel("Date")
plt.ylabel("interest")
plt.grid(True)
plt.show()
kw_list=["cloud computing","data science","machine learning"]
pytrends.build_payload(kw_list,cat=0,timeframe='today 12-m',geo='',gprop='')
compare_df= pytrends.interest_over_time()

plt.figure(figsize=(12,6))
for kw in kw_list:
    plt.plot(compare_df.index,compare_df[kw],label=kw)
plt.title(" Keyword Comparsion Over Time ")
plt.xlabel("Date")
plt.ylabel("interest")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
    