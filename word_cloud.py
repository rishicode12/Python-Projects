from wordcloud import WordCloud
import matplotlib.pyplot as plt

text = "Python Data Science Machine Learning AI Deep Learning AI AI Python Data Analysis Insights Dashboard Visualization Model Training Prediction Accuracy Metrics Statistics Correlation Regression Clustering BigData Python Pandas Numpy Matplotlib MachineLearning"
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)

plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.show()
