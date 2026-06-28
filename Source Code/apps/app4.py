import streamlit as st
import pandas as pd
import plotly.express as px
from apps.project import college_names,college_ranks
import math
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from apps.project import get_result 
from sklearn.tree import DecisionTreeClassifier
def split(dfr):
	training, testing = train_test_split(dataset, test_size=0.25, random_state=5, stratify=dataset[['university_name', 'status']])
	numerical_data = training.select_dtypes(include = ['int64','float','uint8'])
	categorical_data = training.select_dtypes(include = ['object'])
	categorical_features = categorical_data.columns.values
	numerical_features = numerical_data.columns.values
	return training[numerical_features],testing[numerical_features],training['status'],testing['status']
dataset= pd.read_csv('Dataset1.csv')
dfr=dataset

class_names = ['accept', 'reject']
x_train, x_test, y_train, y_test = split(dfr)
def app():
	#st.write(college_ranks[0])
	
	st.title("Dashboard for Prediction Model")
	st.markdown('The dashboard will visualize the prediction model')
	st.sidebar.title("Visualization Selector")
	st.sidebar.markdown("Select the Charts/Plots accordingly:")
	select = st.sidebar.selectbox('Visualization type', ['Average Scores', 'Metrics'], key='1')
	if not st.sidebar.checkbox("Hide", True, key='1'):
		if select == 'Average Scores':
			rank=""
			uni_name=st.selectbox(
				'SELECT THE UNIVERSITY NAME',
				('Select any option','northeastern_university','state_university_of_new_york_at_stony_brook','north_carolina_state_university_raleigh','syracuse_university','university_of_texas_dallas','illinois_institute_of_technology','university_of_california_irvine','texas_a_m_university_college_station','university_of_north_carolina_at_charlotte','indiana_university_bloomington','rochester_institute_of_technology','university_of_colorado_boulder','new_york_university','university_of_texas_arlington','rutgers_university_new_brunswick','university_of_maryland_college_park','george_mason_university','university_of_cincinnati','university_of_texas_austin','carnegie_mellon_university','michigan_technological_university','georgia_institiute_of_technology','clemson_university','university_of_florida','kansas_state_university','worcester_polytechnic_institute','university_of_connecticut','university_of_iowa','university_of_southern_california'),0)
			if uni_name !="Select any option":
				ind=college_names.index(uni_name)
				rank=str(college_ranks[ind])
			else:
				rank=7
			#df=pd.DataFrame(dataset)
			if int(rank)!=7:
				st.markdown("Average Scores Of Accepted Students")
				state_total = get_total_dataframe(dataset,rank)
				st.markdown("Below is the Bar Graph representing average scores")
				#st.info(df)
				state_total_graph = px.bar(
										state_total, 
										x='stat',
										y='Avg',
										labels={'Avg':'Average Scores','stat':'Factors'},
										color='stat')
				st.plotly_chart(state_total_graph)
		if select == 'Metrics':
			st.sidebar.subheader("Choose Classifier")
			classifier = st.sidebar.selectbox("Classifier", ("Support Vector Machine (SVM)", "Decision Tree", "Random Forest"))
			if classifier == 'Support Vector Machine (SVM)':
				if st.sidebar.button("Classify", key='classify'):
					st.subheader("Support Vector Machine (SVM Results)")
					svc_model = SVC(gamma='auto',probability=True)
					#model.fit(x_train, y_train)
					svc_model_results=get_result(svc_model,x_train, x_test, y_train, y_test)
					accuracy1=svc_model_results[3]
					accuracy2=svc_model_results[2]
					y_pred=svc_model_results[9]
					st.write("Test Accuracy = ", accuracy1.round(2))
					st.write("Train Accuracy = ", accuracy2.round(2))
					st.write("Test F1 Score = ",svc_model_results[5])
					st.write("Train F1 Score = ",svc_model_results[4]) 
					st.write("Train Cofusion Matrix ")
					st.write(svc_model_results[0])
					st.write("Test Confusion Matrix ")
					st.write(svc_model_results[1])
			if classifier == 'Desicion Tree':
				if st.sidebar.button("Classify", key='classify'):
					st.subheader("Decision Tree Results")
					decision_tree_model=DecisionTreeClassifier()
					decision_tree_model_results=get_result(decision_tree_model,x_train, x_test, y_train, y_test)
					accuracy1=decision_tree_model_results[3]
					accuracy2=decision_tree_model_results[2]
					y_pred=decision_tree_model_results[9]
					st.write("Test Accuracy = ", accuracy1.round(2))
					st.write("Train Accuracy = ", accuracy2.round(2))
					st.write("Test F1 Score = ",decision_tree_model_results[5])
					st.write("Train F1 Score = ",round(decision_tree_model_results[4],2))
					st.write("Train Cofusion Matrix ")
					st.write(decision_tree_model_results[0])
					st.write("Test Cofusion Matrix ")
					st.write(decision_tree_model_results[1])
			if classifier == 'Random Forest':
				if st.sidebar.button("Classify", key='classify'):
					st.subheader("Random Forest Results")
					random_forest_model=RandomForestClassifier(n_estimators=10)
					random_forest_model_results=get_result(random_forest_model,x_train, x_test, y_train, y_test)
					accuracy1=random_forest_model_results[3]
					accuracy2=random_forest_model_results[2]
					y_pred=random_forest_model_results[9]
					st.write("Test Accuracy = ", accuracy1.round(2))
					st.write("Train Accuracy = ", accuracy2.round(2))
					st.write("Test F1 Score = ",round(random_forest_model_results[5],2))
					st.write("Train F1 Score = ",round(random_forest_model_results[4],2))
					st.write("Train Cofusion Matrix ")
					st.write(random_forest_model_results[0])
					st.write("Test Cofusion Matrix ")
					st.write(random_forest_model_results[1])
						

def split(dfr):
	training, testing = train_test_split(dataset, test_size=0.25, random_state=5, stratify=dataset[['university_name', 'status']])
	numerical_data = training.select_dtypes(include = ['int64','float','uint8'])
	categorical_data = training.select_dtypes(include = ['object'])
	categorical_features = categorical_data.columns.values
	numerical_features = numerical_data.columns.values
	return training[numerical_features],testing[numerical_features],training['status'],testing['status']





		

















	
def get_total_dataframe(dataset,ranking):
	dat=pd.DataFrame(dataset)
	dat=dat[(dat['status']=='accept') & (dat['ranking']==int(ranking))]
	lst=[]
	df1=dat['gre_score']
	lst.append(float(df1.mean()))
	df2=dat[['gre_score_quant']]
	lst.append(float(df2.mean()))
	#st.info(df1)
	df3=dat[['gre_score_verbal']]
	lst.append(float(df3.mean()))
	#print(df3.mean())
	df4=dat[['test_score_toefl']]
	lst.append(float(df4.mean()))
	#print(df4.mean())
	df5=dat[['undergraduation_score']]
	lst.append(float(df5.mean()))
	#print(df5.mean())
	if int(ranking)!=3:
		st.success('GRE SCORE = {}'.format(math.ceil(df1.mean())))
		st.success('GRE QUANT SCORE = {}'.format(math.ceil(float(df2.mean()))))
		st.success('GRE VERBAL SCORE = {}'.format(math.ceil(float(df3.mean()))))
		st.success('TOEFL SCORE = {}'.format(math.ceil(float(df4.mean()))))
		st.success('CGPA = {}'.format(math.ceil(float(df5.mean()))))
		total_dataframe = pd.DataFrame({
						'stat':['gre_score','gre_score_quant','gre_score_verbal','test_score_toefl','undergraduation_score'],
						'Avg':lst})
		return total_dataframe