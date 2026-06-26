import pickle

with open("models/random_forest.pkl", "rb") as f:
    rf_model = pickle.load(f)

with open("models/isolation_forest.pkl", "rb") as f:
    if_model = pickle.load(f)

print(type(rf_model))
print(type(if_model))