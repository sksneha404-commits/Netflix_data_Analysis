## Netflix Data Analysis

## Project Overview

This project focuses on analyzing the Netflix dataset to explore its content library and identify patterns and trends.

The analysis covers Movies and TV Shows, content distribution by country and genre, release years, ratings, yearly content additions, and director contributions.

The project uses Python for data analysis and visualization to extract meaningful insights from the dataset.


## Dataset Information

- **Dataset:** Netflix Movies and TV Shows
- **File name:** `netflix_titles.csv`
- **Total records:** 8,807
- **Total columns:** 12
- **Content types:** Movies and TV Shows
- **Data source:** Netflix titles dataset (CSV format)

The dataset contains information about Netflix titles, including their type, title, director, cast, country, date added, release year, rating, duration, genre, and description.


## Tools & Libraries

The following tools and libraries were used in this project:

- **Python:** Main programming language used for data analysis.
- **Pandas:** Used for data cleaning, manipulation, and analysis.
- **NumPy:** Used for numerical operations.
- **Matplotlib:** Used to create data visualizations.

## Data Cleaning

The following data-cleaning steps were performed:

- Checked the dataset for missing values.
- Checked for duplicate records.
- Replaced missing values in `director`, `cast`, and `country` columns with `"Unknown"`.
- Replaced missing values in `rating` and `duration` columns with `"NA"`.
- Converted the `date_added` column into datetime format.
- Checked the dataset again after cleaning.

These steps helped prepare the dataset for further analysis and visualization.

 
## Exploratory Data Analysis (EDA)

The following areas were explored during the analysis:

- Distribution of Movies and TV Shows.
- Content distribution by country.
- Most popular genres.
- Content distribution by release year.
- Distribution of content ratings.
- Yearly Netflix content additions.
- Comparison of Movies and TV Shows added each year.
- Top 10 directors based on the number of titles.

EDA helped identify patterns and trends in Netflix's content library.


## Data Visualizations

The following visualizations were created using Matplotlib:

### 1. Movies vs TV Shows Distribution
![Content Type Distribution](charts/Content_Type_Distribution.png)

### 2. Top 10 Countries
![Top 10 Countries](charts/Top_10_Country.png)

### 3. Top 10 Genres
![Top 10 Genres](charts/Top_10_Genres.png)

### 4. Content by Release Year
![Content by Release Year](charts/Content_by_Release_Year.png)

### 5. Ratings Distribution
![Ratings Distribution](charts/Rating_Distribution.png)

### 6. Yearly Netflix Content Additions
![Yearly Content Addition](charts/Yearly_Content_Addition.png)

### 7. Movies vs TV Shows Added by Year
![Movies vs TV Shows Added](charts/Movies_vs_TV_Shows_Added.png)

### 8. Top 10 Directors
![Top 10 Directors](charts/Top_Netflix_Directors.png)


## Business Insights

### 1. Movies vs TV Shows
Movies dominate Netflix's content library, accounting for approximately 69.6% of all titles, while TV Shows make up the remaining 30.4%.

### 2. Top 10 Countries
The United States has the highest number of titles in Netflix's content library among all countries.

### 3. Top 10 Genres
International Movies is the most frequently listed genre in the Netflix dataset.

### 4. Content by Release Year
The year 2018 has the highest number of titles in the dataset. A large concentration of titles was released between 2015 and 2020.

### 5. Ratings Distribution
TV-MA is the most common content rating in the Netflix dataset.

### 6. Yearly Netflix Content Additions
Netflix added the highest number of titles in 2019, with 2,016 additions. Content additions increased until 2019, followed by a decline in 2020 and 2021. However, the 2021 data covers only part of the year.

### 7. Movies vs TV Shows Added by Year
Movies had more additions than TV Shows in most years, indicating that Movies contributed more to Netflix's content additions during the observed period.

### 8. Top 10 Directors
Rajiv Chilaka has the highest number of titles among the top 10 directors in the Netflix dataset.


## Conclusion

This project explored the Netflix Movies and TV Shows dataset using Python, Pandas, NumPy, and Matplotlib.

Through data cleaning, exploratory data analysis, and visualization, several patterns were identified in Netflix's content library, including content distribution, popular genres, country-wise contributions, release years, ratings, and yearly content additions.

This project helped strengthen practical skills in data cleaning, data analysis, and data visualization using Python.