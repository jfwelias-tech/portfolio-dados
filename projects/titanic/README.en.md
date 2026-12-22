# Project 04 | Titanic: Would Your Character Survive?

[Português](README.md) · [Try the simulator](https://jfwelias-tech.github.io/portfolio-dados/projects/titanic/en.html)

## The question

Which passenger characteristics were associated with survival in the Titanic dataset, and how well can a simple classification model predict the outcome? This learning dataset contains records for 891 passengers. [View the CSV](https://drive.google.com/file/d/1YBOVngIdbdPAarnzADnPwTjNZuvBQinO/view).

## Approach

Using Python and pandas in Google Colab, I explored age, sex and ticket class. I split the data into 712 training and 179 test records, preserving the survival proportion. Age was missing for 177 passengers; charts use the 714 recorded ages. For modeling, I filled missing ages with a median calculated within each training stage.

I compared logistic regression and a decision tree across the same five training folds. The tree, restricted to three levels, averaged 81.2% accuracy, versus 78.8% for logistic regression. Codex assisted with writing and checking the code. [Read the notebook](Projeto_04_Titanic_Machine_Learning.ipynb) · [Open in Google Colab](https://colab.research.google.com/github/jfwelias-tech/portfolio-dados/blob/master/projects/titanic/Projeto_04_Titanic_Machine_Learning.ipynb).

## Results and limitations

On the held-out test set, the tree correctly classified **137 of 179 passengers (76.5%)**, compared with 110 (61.5%) from always predicting the majority class. It identified 45 of 69 survivors: 65.2% recall and 71.4% precision.

The project page includes an age histogram, survival plot, confusion matrix and decision tree. The sample represents only part of the passengers, and some leaves of the tree contain few examples.

The interactive simulator uses the tree's estimated probability to draw a fictional character's outcome on each voyage. For example, a 12-year-old girl in first class falls into a group where 127 of 133 passengers survived, an estimated 95.5% chance per simulation. This is an illustration based on the model, not a historical prediction for a real person. Fictional game rules, such as luck and zodiac sign, do not enter the trained model.
