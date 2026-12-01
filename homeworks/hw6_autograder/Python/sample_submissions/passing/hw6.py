import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os 

### Question 3: Dogs -----------------------------------------------------------
# Consider the following two data sets:

dataset1 = pd.DataFrame({'dog':['Charlie','Gus', 'Stubby', 'Toni','Pearl'],
                        'nickname':['Charles','Gus The Bus',np.nan,'Toni Bologna','Porl']})
dataset2 = pd.DataFrame({'dog':['Charlie','Gus', 'Toni','Arya','Shelby'],
                        'breed':['Black Lab','Beagle','Golden Retriever', 'Husky',np.nan]})


# Question 3a ------------------------------------------------------------------
# Join/merge the two data sets together in such a way that there is a row for
# every dog, whether or not both tables have information for that dog. Call
# the result merged1.

merged1 = pd.merge(dataset1, dataset2, on='dog', how='outer')


# Question 3b ------------------------------------------------------------------
# Join/merge the two data sets together in such a way that there are only rows
# for every dog in dataset1, whether or not there is information about these
# dogs' breeds. Call the result merged2.

merged2 = pd.merge(dataset1, dataset2, on='dog', how='left')


# Question 3c ------------------------------------------------------------------
# Join/merge the two data sets together in such a way that there are only rows
# for every dog in dataset2, whether or not there is information about the
# dogs' nicknames. Call the result merged3.

merged3 = pd.merge(dataset1, dataset2, on='dog', how='right')


# Question 3d ------------------------------------------------------------------
# Join/merge the two data sets together in such a way that all rows possess
# complete information. Call the result merged4.

# An inner join keeps only dogs in both tables (Charlie, Gus, Toni), and all
# three have both a nickname and a breed, so every row is complete.
merged4 = pd.merge(dataset1, dataset2, on='dog', how='inner')


### Question 4: Iris Data ------------------------------------------------------
# Let's consider Fisher's "Iris" data set [@misc_iris_53] again.


# Question 4a ------------------------------------------------------------------
# Read in iris.csv and store the DataFrame with the name iris. Let it have the
# column names 'a','b','c', 'd' and 'e'.

iris = pd.read_csv('iris.csv', header=None, names=['a', 'b', 'c', 'd', 'e'])


# Question 4b ------------------------------------------------------------------
# Create a DataFrame called name_key that stores correspondences between long
# names and short names. It should have three rows and two columns. The long
# names are the unique values of column five of iris. The short names are
# either 's', 'vers' or 'virg'. Use the column names 'long name' and
# 'short name'.

# sorted() puts the species in alphabetical order (setosa, versicolor,
# virginica) so they line up with 's', 'vers', 'virg'.
name_key = pd.DataFrame({'long name': sorted(iris['e'].unique()),
                         'short name': ['s', 'vers', 'virg']})


# Question 4c ------------------------------------------------------------------
# Merge/join the two data sets together to give iris a new column with
# information about short names. Do not overwrite iris. Rather, give the
# DataFrame a new name: iris_with_short_names. Remove any columns with
# duplicate information.

iris_with_short_names = pd.merge(iris, name_key,
                                 left_on='e', right_on='long name',
                                 how='left')

# 'long name' repeats column 'e', so drop it
iris_with_short_names = iris_with_short_names.drop(columns='long name')


# Question 4d ------------------------------------------------------------------
# Change the first four column names of iris_with_short_names to s_len, s_wid,
# p_len, and p_wid. Use Matplotlib to create a figure with 4 subplots arranged
# into a 2 x 2 grid. On each subplot, plot a histogram of these four columns.
# Make sure to use x-axis labels so viewers can tell which column is being
# plotted in each subplot.

iris_with_short_names = iris_with_short_names.rename(
    columns={'a': 's_len', 'b': 's_wid', 'c': 'p_len', 'd': 'p_wid'})

fig, axes = plt.subplots(2, 2, figsize=(8, 6))
for ax, col in zip(axes.flatten(), ['s_len', 's_wid', 'p_len', 'p_wid']):
    ax.hist(iris_with_short_names[col])
    ax.set_xlabel(col)
    ax.set_ylabel('count')
fig.tight_layout()
plt.show()


# Question 4e ------------------------------------------------------------------
# Let's go back to iris. Change that to long format. Store it as a DataFrame
# called long_iris. Make the column names row, variable and value, in that
# order. Last, make sure it is sorted (simultaneously/once) by row and then
# variable.

long_iris = (iris.reset_index()
                 .rename(columns={'index': 'row'})
                 .melt(id_vars='row', var_name='variable', value_name='value')
                 .sort_values(['row', 'variable'])
                 .reset_index(drop=True))
