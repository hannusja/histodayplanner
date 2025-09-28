#Flexible work day planner for a lab trainee
#Tree maker

# For the purpose of this project I've created synthetic data. If desired dataset exist, 
# it could be used to train this tree instead.

"""
Run this file once first time you use this app.
It will create a reusable decision tree
"""

# Imports
from sklearn.tree import DecisionTreeClassifier
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# Create synthetic dataset
samples = 100

caseload = np.random.randint(0, 1500, samples)
lasout = np.random.randint(3, 10, samples)
techsout = np.random.randint(0, 2, samples)
techcutY = np.random.randint(0, 2000, samples)
techembeddY = np.random.randint(0, 2000, samples)
techcutW = np.random.randint(0, 40, samples)
techembeddW = np.random.randint(0, 40, samples)

synth_lasduties = pd.DataFrame({
    'caseload': caseload,
    'lasout': lasout,
    'techsout': techsout,
    'techcutY': techcutY,
    'techembeddY': techembeddY,
    'techcutW': techcutW,
    'techembeddW': techembeddW,
    'target': np.full(samples, "lasduties", dtype=object)
})

caseload = np.random.randint(0, 599, samples)
lasout = np.random.randint(0, 2, samples)

synth_theory = pd.DataFrame({
    'caseload': caseload,
    'lasout': lasout,
    'techsout': techsout,
    'techcutY': techcutY,
    'techembeddY': techembeddY,
    'techcutW': techcutW,
    'techembeddW': techembeddW,
    'target': np.full(samples, "theory", dtype=object)
})

caseload = np.random.randint(600, 1000, samples)

synth_advanced = pd.DataFrame({
    'caseload': caseload,
    'lasout': lasout,
    'techsout': techsout,
    'techcutY': techcutY,
    'techembeddY': techembeddY,
    'techcutW': techcutW,
    'techembeddW': techembeddW,
    'target': np.full(samples,"advanced", dtype=object)
})

caseload = np.random.randint(600, 1500, samples//4)
lasout = np.random.randint(0, 2, samples//4)
techsout = np.random.randint(0, 10, samples//4)
techcutY = np.random.randint(0, 2000, samples//4)
techembeddY = np.random.randint(0, 2000, samples//4)
techcutW = np.random.randint(0, 20, samples//4)
techembeddW = np.random.randint(20, 40, samples//4)

synthetic_cut1 = pd.DataFrame({
    'caseload': caseload,
    'lasout': lasout,
    'techsout': techsout,
    'techcutY': techcutY,
    'techembeddY': techembeddY,
    'techcutW': techcutW,
    'techembeddW': techembeddW,
    'target': np.full(samples//4, "cut", dtype=object)
})

techcutW = np.random.randint(0, 10, samples//4)
techembeddW = np.random.randint(10, 20, samples//4)

synthetic_cut2 = pd.DataFrame({
    'caseload': caseload,
    'lasout': lasout,
    'techsout': techsout,
    'techcutY': techcutY,
    'techembeddY': techembeddY,
    'techcutW': techcutW,
    'techembeddW': techembeddW,
    'target': np.full(samples//4, "cut", dtype=object)
})

techcutY = np.random.randint(0, 1000, samples//4)
techembeddY = np.random.randint(1000, 2000, samples//4)
techcutW = np.random.randint(0, 40, samples//4)
techembeddW = np.random.randint(0, 40, samples//4)

synthetic_cut3 = pd.DataFrame({
    'caseload': caseload,
    'lasout': lasout,
    'techsout': techsout,
    'techcutY': techcutY,
    'techembeddY': techembeddY,
    'techcutW': techcutW,
    'techembeddW': techembeddW,
    'target': np.full(samples//4, "cut", dtype=object)
})

techcutY = np.random.randint(0, 500, samples//4)
techembeddY = np.random.randint(500, 1000, samples//4)

synthetic_cut4 = pd.DataFrame({
    'caseload': caseload,
    'lasout': lasout,
    'techsout': techsout,
    'techcutY': techcutY,
    'techembeddY': techembeddY,
    'techcutW': techcutW,
    'techembeddW': techembeddW,
    'target': np.full(samples//4, "cut", dtype=object)
})

caseload = np.random.randint(600, 1500, samples//2)
lasout = np.random.randint(0, 2, samples//2)
techsout = np.random.randint(0, 10, samples//2)
techcutY = np.random.randint(0, 2000, samples//2)
techembeddY = np.random.randint(0, 2000, samples//2)
techcutW = np.random.randint(20, 40, samples//2)
techembeddW = np.random.randint(0, 20, samples//2)

synthetic_embedd1 = pd.DataFrame({
    'caseload': caseload,
    'lasout': lasout,
    'techsout': techsout,
    'techcutY': techcutY,
    'techembeddY': techembeddY,
    'techcutW': techcutW,
    'techembeddW': techembeddW,
    'target': np.full(samples//2, "embedd", dtype=object)
})

techcutW = np.random.randint(10, 20, samples//2)
techembeddW = np.random.randint(0, 10, samples//2)

synthetic_embedd2 = pd.DataFrame({
    'caseload': caseload,
    'lasout': lasout,
    'techsout': techsout,
    'techcutY': techcutY,
    'techembeddY': techembeddY,
    'techcutW': techcutW,
    'techembeddW': techembeddW,
    'target': np.full(samples//2, "embedd", dtype=object)
})

frames = [synth_lasduties, synth_advanced, synth_theory, synthetic_cut1, synthetic_cut2, synthetic_cut3, synthetic_cut4, synthetic_embedd1, synthetic_embedd2]

synth_dataset = pd.concat(frames)

# Train tree, check accuracy
X = synth_dataset.drop('target', axis=1)
y = synth_dataset['target']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)

labtree = DecisionTreeClassifier(criterion="entropy")
labtree.fit(X_train, y_train)
y_pred = labtree.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy on current dataset: {accuracy}")

# Save tree
joblib.dump(labtree, 'labtree.joblib')