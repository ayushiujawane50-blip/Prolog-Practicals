# Weather Prediction using Bayes Theorem

def predict_weather(p_rain, p_cloud_rain, p_cloud):

    probability = (p_cloud_rain * p_rain) / p_cloud

    return probability


# Prior probability of rain
p_rain = 0.3

# Probability of clouds when it rains
p_cloud_rain = 0.8

# Total probability of clouds
p_cloud = 0.5

result = predict_weather(p_rain, p_cloud_rain, p_cloud)

print("Probability of Rain:", round(result, 2))
print("Percentage:", round(result * 100, 2), "%")

if result >= 0.7:
    print("Weather Prediction: Heavy chance of rain")
elif result >= 0.4:
    print("Weather Prediction: Moderate chance of rain")
else:
    print("Weather Prediction: Low chance of rain")