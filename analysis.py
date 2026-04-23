import matplotlib.pyplot as plt
import pandas as pd



wheather = pd.read_csv('wheather.csv')
print(wheather.head(5))
print(wheather.shape)
wheather.info()
print(wheather.describe())

print(wheather[wheather['cloud']== 'rainy' ])
print(wheather[(wheather['temperature'] > 40  )& ( wheather['humidity']<50)])

print(wheather.groupby('cloud').mean())
wheather['heat_index'] = wheather['temperature'] + (wheather['humidity'])/10
print(wheather['heat_index'])
print(wheather.head())

plt.plot(wheather.index,wheather['temperature'])
plt.title('Wheather')
plt.xlabel('Number of days')
plt.xlabel('Number of days')
plt.ylabel('temperature')
plt.figure()
plt.hist(wheather['temperature'], bins=10)
plt.figure()
cloud_count = wheather.groupby('cloud').count()
print(cloud_count.index)
print(cloud_count['temperature'])
plt.bar(cloud_count.index, cloud_count['temperature'])
plt.show()
