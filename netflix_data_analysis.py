import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 
import os

os.chdir(r"C:\Users\sksne\Desktop\my\python\Netflix_data_Analysis")
df=pd.read_csv("netflix_titles.csv",encoding="utf-8")
df_clean=df.copy()
# print(os.getcwd())
# print(os.listdir())
df.info()
print(df.head(10))
missing_value=df.isnull().sum()
print(df[df["director"].isnull()])
type_count=df["type"].value_counts()
print(type_count)
release_year_count=df["release_year"].value_counts()    #.idxmax() to get only highest value
print(release_year_count.idxmax())
rating_count=df["rating"].value_counts()
print(rating_count.idxmax())
country_count=df["country"].value_counts()
print(country_count.idxmax())

duplicate_count=df.duplicated().sum()
print(duplicate_count)
print(df["show_id"].duplicated().sum())
print(df["type"].nunique())
print(df["rating"].nunique())
print(missing_value)

"""fillin missing values"""
df_clean["director"]=df_clean["director"].fillna("Unknown")
df_clean["cast"]=df_clean["cast"].fillna("Unknown")
df_clean["country"]=df_clean["country"].fillna("Unknown")
df_clean["rating"]=df_clean["rating"].fillna("Unknown")
df_clean["duration"]=df_clean["duration"].fillna("Unknown")
print(df_clean.isnull().sum())

"""formating the data column"""
print(df["date_added"].isnull().sum())
print(df_clean["date_added"].dtype)
df_clean["date_added"]=pd.to_datetime(df_clean["date_added"].str.strip(),errors="coerce")
print(df_clean["date_added"].dtype)
first_added_date=df_clean["date_added"].min()
last_added_date=df_clean["date_added"].max()
print(first_added_date,last_added_date)             #.year for only year

df_clean.info()
print(df["date_added"].isnull().sum())
print(df["date_added"].shape)

print(df.loc[df_clean["date_added"].isnull(), "date_added"].unique())


"""EDA"""
"""release year analysis"""
earlist_release_year=df_clean["release_year"].min()
latest_release_year=df_clean["release_year"].max()
print(earlist_release_year)
print(latest_release_year)
release_year_count=df_clean["release_year"].value_counts().sort_index()    #.idxmax() to get only highest value
print(release_year_count.idxmax())
print(release_year_count.head(10))


"""Country Analysis"""
country_split=df_clean["country"].str.split(",")
country_explod=country_split.explode().str.strip()
total_country=country_explod.value_counts()
print(total_country.head(10))
print(total_country.idxmax())
print(total_country.max())

"""gener(listed_in) analysis"""
# print(df_clean["listed_in"].head(10))
gener_split=df_clean["listed_in"].str.split(",").explode().str.strip()
total_gener=gener_split.value_counts()
print(total_gener.head(10))
print(total_gener.idxmax())
print(total_gener.max())

"""Director and Cast Analysis"""
director_split=df_clean["director"].str.split(",").explode().str.strip()
total_director=director_split.value_counts()
print(total_director.head(10))
print(total_director.idxmax())
print(total_director.max())

cast_split=df_clean["cast"].str.split(",").explode().str.strip()
total_cast=cast_split.value_counts()
print(total_cast.head(10))
print(total_cast.idxmax())
print(total_cast.max())

total_title_unknown_dir=df_clean["director"].eq("Unknown").sum()
print(total_title_unknown_dir)

"""Rating Analysis"""
total_rating=df_clean["rating"].value_counts()
print(total_rating)
print(total_rating.max())
print(total_rating.idxmax())
rating_compare=df_clean.groupby(["type","rating"]).size().sort_values(ascending=(False))
print(rating_compare)
total_rating.drop("NA", errors="ignore")



"""duration Analysis"""


"""Content Addtion Analysis"""
"""yearly"""
addtion_year=df_clean["date_added"].dt.year
year_count=addtion_year.value_counts()
print(year_count)

highest_addtion_year=year_count.idxmax()
highest_addtion_yearcount=year_count.max()
print(highest_addtion_year)
"""monthly"""
addtion_month=df_clean["date_added"].dt.month
month_count=addtion_month.value_counts()
print(month_count)
highest_addtion_month=month_count.idxmax()
highest_addtion_monthcount=month_count.max()


"""yearly Addtion of Movie And tv Show"""
df_clean["added_year"]=df_clean["date_added"].dt.year
content_added_yearly=df_clean.groupby(["added_year","type"]).size().unstack(fill_value=0)
print(content_added_yearly)



"""DATA VISUALIZATION """
"""Netflix Movie and TV Show"""
content_type=df_clean["type"].value_counts()
print(content_type)
plt.pie(content_type.values,labels=content_type.index,autopct='%1.1f%%')
plt.title("Netflix Movie and TV Show")
plt.savefig("charts/Content_type_Distribution.png")
plt.show()



"""Top 10 Country"""
top_10Country=total_country.head(10)
bars=plt.barh(top_10Country.index,top_10Country.values)
plt.title("Top 10 Country by Netflix Title")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.bar_label(bars,fmt='%.0f')
plt.tight_layout()
plt.savefig("charts/Top_10_Country.png")

plt.show()


"""Top 10 Genres"""
top_10Genres=total_gener.head(10)
bars=plt.barh(top_10Genres.index,top_10Genres.values)
plt.title("Top 10 Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Geners")
plt.bar_label(bars,fmt='%.0f')
plt.tight_layout()
plt.savefig("charts/Top_10_Genres.png")

plt.show()


"""Content release by year"""
plt.bar(release_year_count.index,release_year_count.values)
plt.title("Netflix content by Release Year")
plt.xlabel("Release year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.savefig("charts/Content_by_release_year.png")

plt.show()


"""Rating Distribution"""
rating_chart=total_rating.drop("NA",errors="ignore")
bars=plt.barh(rating_chart.index,rating_chart.values)
plt.title("Netflix Content Rating Distribution")
plt.xlabel("Number of Rating")
plt.ylabel("Rating")
plt.bar_label(bars,fmt="%.0f")
plt.tight_layout()
plt.savefig("charts/Rating_Distribution.png")

plt.show()

"""Yearly Content Addtions"""
yearly_addtion=year_count.sort_index()
plt.plot(yearly_addtion.index,yearly_addtion.values,marker='o')
plt.title("Yearly Netflix Content Additions")
plt.xlabel("Year")
plt.ylabel("Number of titles added")
plt.grid(axis='y',linestyle='--',alpha=0.5)
plt.tight_layout()
plt.savefig("charts/Yearly_Content_Addtion.png")

plt.show()


"""Movies vs TV Shows Added by Year"""
x = np.arange(len(content_added_yearly))
width=0.4
plt.bar(x - width/2, content_added_yearly["Movie"], width,label="Movie")
plt.bar(x + width/2, content_added_yearly["TV Show"], width, label="TV Show")
plt.xticks(x, content_added_yearly.index, rotation=45)
plt.title("Movies vs TV Shows Added by Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.legend()
plt.tight_layout()
plt.savefig("charts/Movies_vs_TV_Shows_Added.png")

plt.show()


"""Top 10 Director"""
top_10Directors=total_director.drop("Unknown",errors="ignore").head(10)
bars=plt.barh(top_10Directors.index,top_10Directors.values)
plt.title("Top 10 Netflix Directors")
plt.xlabel("Number of Titles")
plt.ylabel("Directors")
plt.bar_label(bars,fmt='%.0f')
plt.tight_layout()
plt.savefig("charts/Top_Netflix_Directors.png")
plt.show()