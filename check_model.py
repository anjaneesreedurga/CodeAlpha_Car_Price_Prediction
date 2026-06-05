import pickle

model = pickle.load(open("car_model.pkl", "rb"))

print(model.feature_names_in_)