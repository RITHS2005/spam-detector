import pickle

model = pickle.load(open('model2.o.pkl', 'rb'))

print(type(model))
print(model)
print(hasattr(model, "classes_"))