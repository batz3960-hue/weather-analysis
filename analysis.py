import matplotlib.pyplot as plt
import pandas as pd



weather = pd.read_csv('weather.csv')
print(weather.head(5))
print(weather.shape)
weather.info()
print(weather.describe())

print(weather[weather['cloud']== 'rainy' ])
print(weather[(weather['temperature'] > 40  )& ( weather['humidity']<50)])

print(weather.groupby('cloud').mean())
weather['heat_index'] = weather['temperature'] + (weather['humidity'])/10
print(weather['heat_index'])
print(weather.head())

plt.plot(weather.index,weather['temperature'])
plt.title('Wheather')
plt.xlabel('Number of days')
plt.xlabel('Number of days')
plt.ylabel('temperature')
plt.figure()
plt.hist(weather['temperature'], bins=10)
plt.figure()
cloud_count = weather.groupby('cloud').count()
print(cloud_count.index)
print(cloud_count['temperature'])
plt.bar(cloud_count.index, cloud_count['temperature'])
plt.show()
