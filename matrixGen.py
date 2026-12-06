import os
import time

import helper
import numpy as np
from sklearn.metrics import confusion_matrix, classification_report
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score

sample = []
output = []
path = "samples"
print("Collecting outputs")
strt = time.time()

for f in sorted(os.listdir(path)):
    currency = ""
    for i in f:
        if i == ' ':
            break
        currency = currency + i
    sample.append(currency)
    r = helper.currency_detection(os.path.join(path, f))
    output.append(r)

actual = np.array(sample)
predicted = np.array(output)

print(actual)
print(predicted)
end = time.time()

print("time taken  = " + str(end - strt))

cm = confusion_matrix(actual, predicted)

sns.heatmap(cm,
            annot=True,
            fmt='g',
            xticklabels=['0', '10', '101', '11', '20', '200', '21', '500', '51'],
            yticklabels=['0', '10', '101', '11', '20', '200', '21', '500', '51'])
plt.ylabel('Actual', fontsize=13)
plt.xlabel('Prediction', fontsize=13)
plt.title('Confusion Matrix', fontsize=17)
plt.show()

accuracy = accuracy_score(actual, predicted)
print("Accuracy   :", accuracy)

print(classification_report(actual, predicted))