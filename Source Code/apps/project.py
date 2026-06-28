#!/usr/bin/env python
# coding: utf-8

# In[47]:


import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score,f1_score,confusion_matrix
#from sklearn.model_selection import GridSearchCV
#from ML_Model import dataset

# In[48]:


dataset = pd.read_csv('Dataset1.csv')

# In[49]:


dataset.head()


# In[50]:


dataset.university_name.value_counts()


# In[51]:


target_universities=dataset.university_name.unique().tolist()


# In[52]:


from sklearn.utils import resample


# In[53]:


resampled_dfs=[]
resampled_df = pd.DataFrame()
for each in target_universities:
    if dataset[(dataset.university_name==each )].shape[0]> 600:
        
        resampled_dfs.append(resample(dataset[(dataset.university_name==each )&(dataset.status=='accept')],replace=True,n_samples=300,random_state=123))
        resampled_dfs.append(resample(dataset[(dataset.university_name==each) &(dataset.status=='reject')],replace=True,n_samples=300,random_state=123))
        
    elif dataset[(dataset.university_name==each )].shape[0] < 200:
        resampled_dfs.append(resample(dataset[(dataset.university_name==each )&(dataset.status=='accept')],replace=True,n_samples=125,random_state=123))
        resampled_dfs.append(resample(dataset[(dataset.university_name==each) &(dataset.status=='reject')],replace=True,n_samples=125,random_state=123))
    else:
        resampled_dfs.append(dataset[(dataset.university_name==each )&(dataset.status=='accept')])
        resampled_dfs.append(dataset[(dataset.university_name==each )&(dataset.status=='reject')])
        

resampled_df = pd.concat( [ f for f in resampled_dfs ] )


# In[54]:


training, testing = train_test_split(dataset, test_size=0.25, random_state=5, stratify=dataset[['university_name', 'status']])
print(testing[0:5])


# In[55]:


numerical_data = training.select_dtypes(include = ['int64','float','uint8'])
categorical_data = training.select_dtypes(include = ['object'])
categorical_features = categorical_data.columns.values
numerical_features = numerical_data.columns.values
numerical_features
print(numerical_features)


# In[56]:


def get_result(model, X_train, X_test, Y_train, Y_test):
    print(X_test[0:5])
    sc = StandardScaler() 
    sc.fit(X_train)
    X_train = sc.transform(X_train)
    X_test = sc.transform(X_test) 
    model.fit(X_train, Y_train)
   
    y_pred = model.predict(X_test)
    y_train_pred = model.predict(X_train)
    prob_test=pd.DataFrame(model.predict_proba(X_test))
    prob_train=pd.DataFrame(model.predict_proba(X_train))
    test_f1_score = f1_score(Y_test, y_pred,pos_label='accept')
    train_f1_score = f1_score(Y_train, y_train_pred,pos_label='accept')
    train_accuracy=accuracy_score(Y_train, y_train_pred)
    test_accuracy=accuracy_score(Y_test, y_pred)
    test_cm = confusion_matrix(Y_test, y_pred,labels=['accept','reject'])
    train_cm = confusion_matrix(Y_train, y_train_pred,labels=['accept','reject'])
    model_name.append(model)
    model_train_acc.append(train_accuracy)
    model_test_accuracy.append(test_accuracy)
    model_test_f1.append(test_f1_score)
    model_train_f1.append(train_f1_score)
    return [train_cm,test_cm,train_accuracy,test_accuracy,train_f1_score, test_f1_score, prob_train,prob_test, y_pred,y_train_pred, model,sc]


# In[57]:


model_name=[]
model_train_acc=[]
model_test_accuracy=[]
model_train_f1=[]
model_test_f1=[]


# In[64]:


from sklearn.svm import SVC
#from app import l
import pickle
import numpy as np
svc_model=SVC(gamma='auto',probability=True)
sc = StandardScaler()
X_train = training[numerical_features] 
#X_test= testing[numerical_features]
#Y_train = training['status']
#Y_test = testing['status']

#sc.fit(X_train)
#X_train = sc.transform(X_train)
#X_test = sc.transform(X_test) 
#svc_model.fit(X_train, Y_train)
college_names=['northeastern_university','state_university_of_new_york_at_stony_brook','north_carolina_state_university_raleigh','syracuse_university','university_of_texas_dallas','illinois_institute_of_technology','university_of_california_irvine','texas_a_m_university_college_station','university_of_north_carolina_at_charlotte','indiana_university_bloomington','rochester_institute_of_technology','university_of_colorado_boulder','new_york_university','university_of_texas_arlington','rutgers_university_new_brunswick','university_of_maryland_college_park','george_mason_university','university_of_cincinnati','university_of_texas_austin','carnegie_mellon_university','michigan_technological_university','georgia_institiute_of_technology','clemson_university','university_of_florida','kansas_state_university','worcester_polytechnic_institute','university_of_connecticut','university_of_iowa','university_of_southern_california']
college_ranks=[15,35,49,118,52,97,23,31,30,48,66,58,22,64,25,10,59,130,16,1,117,9,89,62,115,79,70,71,19]
string='314 168 146 109.0 3.26 13 0 66'
data = string.split()
print(data)
print("Type:", type(data))
print("Length:", len(data))

for i in range(8):
    print(data[i])
data = [float(x.strip()) for x in data]

for i in range(8):
    print(data[i])

data_np = np.asarray(data, dtype = float)
data_np = data_np.reshape(1,-1)
    #out, acc, t = predict_svm(clf, data_np)
sc.fit_transform(X_train) 

inp = sc.transform(data_np)




 



   
#y_pred = svc_model_results[11].predict(X_test[0:1])
svc_model_results=get_result(svc_model,training[numerical_features],testing[numerical_features],training['status'],testing['status'])
y_pred = svc_model_results[10].predict(inp)
print(svc_model_results[1])
# save the model to disk
#filename = 'svc_model.pkl'
#pickle.dump(svc_model_results[11],open(filename, 'wb'))
pickle.dump(svc_model_results[10],open('pred_model.pkl','wb'));
model=pickle.load(open('pred_model.pkl','rb'));
#print(X_test)



# In[65]:


print('test_accuracy:',svc_model_results[3])
print('train_accuracy:',svc_model_results[2])
print('test_f1_score:',svc_model_results[5])
print('train_f1_score:',svc_model_results[4])


# In[66]:


from sklearn.tree import DecisionTreeClassifier
decision_tree_model=DecisionTreeClassifier()

decision_tree_model_results=get_result(decision_tree_model,training[numerical_features],testing[numerical_features],training['status'],testing['status'])


# In[67]:


print('test_accuracy:',decision_tree_model_results[3])
print('train_accuracy:',decision_tree_model_results[2])
print('test_f1_score:',decision_tree_model_results[5])
print('train_f1_score:',decision_tree_model_results[4])


# In[68]:


from sklearn.ensemble import RandomForestClassifier
random_forest_model=RandomForestClassifier(n_estimators=10)

random_forest_model_results=get_result(random_forest_model,training[numerical_features],testing[numerical_features],training['status'],testing['status'])

print('test_accuracy:',random_forest_model_results[3])
print('train_accuracy:',random_forest_model_results[2])
print('test_f1_score:',random_forest_model_results[5])
print('train_f1_score:',random_forest_model_results[4])
pickle.dump(random_forest_model_results[10],open('pred2_model.pkl','wb'));
model=pickle.load(open('pred2_model.pkl','rb'));


# In[ ]:





