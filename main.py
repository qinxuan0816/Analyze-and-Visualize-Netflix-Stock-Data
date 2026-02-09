import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Import data
netflix_stocks = pd.read_csv("NFLX.csv")
print(netflix_stocks.head())

dowjones_stocks = pd.read_csv("DJI.csv")
print(dowjones_stocks.head())

netflix_stocks_quarterly = pd.read_csv('NFLX_daily_by_quarter.csv')
print(netflix_stocks_quarterly.head())

#Rename Adj close
netflix_stocks.rename(columns = {'Adj Close':'Price'}, inplace = True)
netflix_stocks_quarterly.rename(columns = {'Adj Close':'Price'}, inplace = True)
print(netflix_stocks.head())
print(netflix_stocks_quarterly.head())

#Visualize quarterly data
ax = sns.violinplot(x = 'Quarter', y = 'Price', data = netflix_stocks_quarterly)
ax.set_title('Distribution of 2017 Netflix Stock Prices by Quarter')
ax.set_ylabel('Closing Stock Price')
ax.set_xlabel('Business Quarters in 2017')

#Measure Performance of Earnings per Share
x_position = [1, 2, 3, 4]
char_labels = ['1Q2017', '2Q2017', '3Q2017', '4Q2017']

earning_autual = [.4, .15, .29, .41]
earning_estimate = [.37, .15, .32, .41]

fig, ax = plt.subplots()
plt.scatter(x_position, earning_autual, color = 'red', alpha = 0.5)
plt.scatter(x_position, earning_estimate,color = 'blue', alpha = 0.5)
plt.legend(['Actual', 'Estimate'])
plt.xticks(x_position, char_labels)
plt.title('Earning Per Share in Cents')

#Visualize Earning and Revenue Side by Side
revenue_by_quarter = [2.79, 2.98, 3.29, 3.7]
earning_by_quarter = [.0656, .12959, .18552, .29012]
quarter_labels = ['2Q2017', '3Q2017', '4Q2017', '1Q2018']

import numpy as np
indx = np.arange(len(quarter_labels))
bar_width = 0.35

fig, ax = plt.subplots()
revenue_bar = ax.bar(indx - bar_width / 2, revenue_by_quarter, bar_width, label = 'Revenue')
earning_bar = ax.bar(indx + bar_width / 2, earning_by_quarter, bar_width, label = 'Earning')
ax.set_xticks(indx)
ax.set_xticklabels(quarter_labels)
ax.legend()
plt.show()

#Comparing to the Dow Jones Industrial Average
from matplotlib.pyplot import figure 
figure(figsize = (20, 12), dpi = 80)
ax1 = plt.subplot(1, 2, 1)
plt.plot(netflix_stocks['Date'], netflix_stocks['Price'])
plt.title('Netflix', fontsize = 24)
plt.ylabel('Stocks Price', fontsize = 24)
plt.xlabel('Date', fontsize = 24)
plt.yticks(fontsize = 16)
plt.xticks(fontsize = 16, rotation = 45)

ax2 = plt.subplot(1, 2, 2)
plt.plot(dowjones_stocks['Date'], dowjones_stocks['Price'])
plt.title('Dow Jones', fontsize = 24)
plt.ylabel('Stock Price', fontsize = 24)
plt.xlabel('Date', fontsize = 24)
plt.yticks(fontsize = 16)
plt.xticks(fontsize = 16, rotation = 45)

plt.show()