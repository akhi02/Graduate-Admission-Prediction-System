import pandas as pd
import numpy as np
import pickle
import streamlit as st
from apps.project import X_train
from apps.project import college_names,college_ranks
from sklearn.preprocessing import StandardScaler
sc=StandardScaler()
dataset = pd.read_csv('Dataset1.csv')

model=pickle.load(open('pred2_model.pkl','rb'));

def welcome():
	return 'welcome all'
ranking=""
@st.cache()
def prediction(gre_score,gre_score_quant,gre_score_verbal ,test_score_toefl,undergraduation_score,work_ex,papers_published,ranking):
	string=gre_score+' '+gre_score_quant+' '+gre_score_verbal+' '+test_score_toefl+' '+undergraduation_score+' '+work_ex+' '+papers_published+' '+ranking
	data = string.split()
	print(data)
	print("Type:", type(data))
	print("Length:", len(data))
	data = [float(x.strip()) for x in data]
	data_np = np.asarray(data, dtype = float)
	data_np = data_np.reshape(1,-1)
	sc.fit_transform(X_train) 
	inp = sc.transform(data_np)
	prediction = model.predict(inp)
	#print(prediction)
	return prediction
def get_total_dataframe(dataset,ranking):
	dat=pd.DataFrame(dataset)
	dat=dataset
	dat=dat[(dat['status']=='accept') & (dat['ranking']==int(ranking))]
	lst=[]
	df1=dat['gre_score']
	lst.append(float(df1.mean()))
	df2=dat[['gre_score_quant']]
	lst.append(float(df2.mean()))
	st.info(df1)
	df3=dat[['gre_score_verbal']]
	lst.append(float(df3.mean()))
	print(df3.mean())
	df4=dat[['test_score_toefl']]
	lst.append(float(df4.mean()))
	print(df4.mean())
	df5=dat[['undergraduation_score']]
	lst.append(float(df5.mean()))
	print(df5.mean())
	df6=dat[['work_ex']]
	lst.append(float(df6.mean()))
	print(df6.mean())
	df7=dat[['papers_published']]
	lst.append(float(df7.mean()))
	print(df7.mean())
	st.info(lst)
	total_dataframe = pd.DataFrame({
					'stat':['gre_score','gre_score_quant','gre_score_verbal','test_score_toefl','undergraduation_score','work_ex','papers_published'],
					'Avg':lst})
	return total_dataframe
def app():
	html_temp = """
	<div style ="background-color:white;padding:13px">
	<h1 style="color:black;text-align:center;">STUDENT DETAILS</h1>
	<h3 style ="color:black;text-align:center;">GRADUATE ADMISSION PREDICTION APP </h3>
	</div>
	"""
	st.markdown(html_temp, unsafe_allow_html = True)
	gre_score = st.text_input("GRE SCORE",'Type Here')
	if(gre_score!='Type Here'): 
		if(len(gre_score)==0 or int(gre_score)<0 or int(gre_score)>340):
			st.error('Enter Valid GRE Score')
	gre_score_quant = st.text_input("GRE QUANT SCORE", "Type Here")
	if(gre_score_quant!='Type Here'): 
		if(len(gre_score_quant)==0 or int(gre_score_quant)<0 or int(gre_score_quant)>170):
			st.error('Enter Valid GRE QUANT Score')
	gre_score_verbal = st.text_input("GRE VERBAL SCORE", "Type Here")
	if(gre_score_verbal!='Type Here'):
		if(len(gre_score_verbal)==0 or int(gre_score_verbal)<0 or int(gre_score_verbal)>170):
			st.error('Enter Valid GRE VERBAL Score')
	test_score_toefl = st.text_input("TOEFL SCORE", "Type Here")
	if(test_score_toefl!='Type Here'): 
		if(len(test_score_toefl)==0 or int(test_score_toefl)<0 or int(test_score_toefl)>120):
			st.error('Enter Valid TOEFL Score')
	undergraduation_score = st.text_input("UNDERGRADUATION CGPA", "Type Here")
	if(undergraduation_score!='Type Here'):
		if(len(undergraduation_score)==0 or float(undergraduation_score)<0 or float(undergraduation_score)>10.0):
			st.error('Enter Valid CGPA Score')
	work_ex = st.text_input("WORK EXPERIENCE", "Type Here")
	if(work_ex!='Type Here'):
		if(len(work_ex)==0 or int(work_ex)<0):
			st.error('Enter Valid Work Experience')
	papers_published = st.text_input("NO OF RESEARCH PAPERS PUBLISHED", "Type Here")
	if(papers_published!='Type Here'):
		if(len(papers_published)==0 or int(papers_published)<0):
			st.error('Enter Valid No of Papers Published')
	name=st.selectbox(
		'SELECT THE UNIVERSITY NAME',
		('Select any option','northeastern_university','state_university_of_new_york_at_stony_brook','north_carolina_state_university_raleigh','syracuse_university','university_of_texas_dallas','illinois_institute_of_technology','university_of_california_irvine','texas_a_m_university_college_station','university_of_north_carolina_at_charlotte','indiana_university_bloomington','rochester_institute_of_technology','university_of_colorado_boulder','new_york_university','university_of_texas_arlington','rutgers_university_new_brunswick','university_of_maryland_college_park','george_mason_university','university_of_cincinnati','university_of_texas_austin','carnegie_mellon_university','michigan_technological_university','georgia_institiute_of_technology','clemson_university','university_of_florida','kansas_state_university','worcester_polytechnic_institute','university_of_connecticut','university_of_iowa','university_of_southern_california'),0)
	result=""    
	if name !="Select any option":
		ind=college_names.index(name)
		ranking=str(college_ranks[ind])
	if st.button("Predict"):
		if(not gre_score or not gre_score_quant or not gre_score_verbal or not test_score_toefl or not undergraduation_score or not work_ex or not papers_published):
			st.error('Fill all the details')
		else:
			result = prediction(gre_score,gre_score_quant,gre_score_verbal ,test_score_toefl,undergraduation_score,work_ex,papers_published,ranking)
			if result=='accept':
				st.success('You have chance of getting admission in the {}'.format(name))	
			else:
				st.error('You have no chance of getting admission in the {}'.format(name))

