import streamlit as st
import plotly.express as px
import pandas as pd
from apps.project import college_names,college_ranks
import math
#rank=""

def app():
	rank=""
	uni_name=st.selectbox(
		'SELECT THE UNIVERSITY NAME',
		('Select any option','northeastern_university','state_university_of_new_york_at_stony_brook','north_carolina_state_university_raleigh','syracuse_university','university_of_texas_dallas','illinois_institute_of_technology','university_of_california_irvine','texas_a_m_university_college_station','university_of_north_carolina_at_charlotte','indiana_university_bloomington','rochester_institute_of_technology','university_of_colorado_boulder','new_york_university','university_of_texas_arlington','rutgers_university_new_brunswick','university_of_maryland_college_park','george_mason_university','university_of_cincinnati','university_of_texas_austin','carnegie_mellon_university','michigan_technological_university','georgia_institiute_of_technology','clemson_university','university_of_florida','kansas_state_university','worcester_polytechnic_institute','university_of_connecticut','university_of_iowa','university_of_southern_california'),0)
	if uni_name !="Select any option":
		ind=college_names.index(uni_name)
		rank=str(college_ranks[ind])
	else:
		rank=7
	dataset= pd.read_csv('Dataset1.csv')
	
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