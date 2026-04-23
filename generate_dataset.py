import numpy as np
import csv


wheather = ['temperature', 'humidity','cloud']

temperature = np.random.randint(25, 48 ,365)

print(temperature)

humidity = np.random.randint(0 , 100 , 365)
print(humidity)




cloud = np.random.choice(['clear','clody','rainy'], size =365 )
print(cloud)

with open ('wheather.csv','w' ,newline='') as f:
    write = csv.DictWriter(f, fieldnames=['temperature', 'humidity','cloud'])
    write.writeheader()
    
    for i in range(365):
        write.writerow({
            'temperature': temperature[i],
            'humidity'   : humidity[i],
            'cloud'      : cloud[i]
        })



