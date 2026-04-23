import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title='Startup Analysis',layout='wide')

df = pd.read_csv('startup_cleand.csv')
df['date']=df['date'].str.replace('05/072018','05/07/2018')
df['date']=df['date'].str.replace('01/07/015','01/07/2015')
df['date']=df['date'].str.replace('12/05.2015','12/05/2015')
df['date']=df['date'].str.replace('13/04.2015','13/04/2015')
df['date']=df['date'].str.replace('15/01.2015','15/01/2015')
df['date']=df['date'].str.replace('22/01//2015','22/01/2015')
df['date'] = pd.to_datetime(df['date'])
df['month'] =  df['date'].dt.month
df['year'] =  df['date'].dt.year


def load_overall_analysis():
    st.title("Overall Analysis")
    # total invested amount
    total = round(df['amount'].sum())

    # max amount infused in a startup
    max_funding = df.groupby('startup')['amount'].max().sort_values(ascending=False).head(1).values[0]

    # avg ticket size
    avg_funding = df.groupby('startup')['amount'].sum().mean()

    #total funded startups
    total_funded_startups = df['startup'].nunique()
    col1,col2,col3,col4 = st.columns(4)
    with col1:
        st.metric("Total Amount", str(total)+'Cr')

    with col2:
        st.metric("Max Funding",str(round(max_funding))+"Cr")

    with col3:
        st.metric("Average Funding",str(round(avg_funding))+"Cr")
    with col4:
        st.metric('Total Funded Startups',str(total_funded_startups))

    st.header("MoM Graph")

    selected_option = st.selectbox('Select Type',['Total','Count'])
    if selected_option== "Total":
        tempdf = df.groupby(['year', 'month'])['amount'].sum().reset_index()
    else:
        tempdf = df.groupby(['year', 'month'])['amount'].count().reset_index()

    tempdf['x_axis'] = tempdf['month'].astype('str') + '-' + tempdf['year'].astype('str')

    fig7, ax7 = plt.subplots()
    ax7.plot(tempdf['x_axis'],tempdf['amount'])
    st.pyplot(fig7)


def load_investors(investor):
    st.title(investor)

    # load the recent 5 investnment of the investor
    last5_df =  df[df['investors'].str.contains(investor)].head()[['date','startup','vertical','city','round','amount']]
    st.subheader('Most Recent Investments')
    st.dataframe(last5_df)

    col1,col2 = st.columns(2)
    with col1:
        #Biggest Investmen
        big_series =  df[df['investors'].str.contains(investor)].groupby('startup')['amount'].sum().sort_values(ascending=False).head()
        st.subheader('Biggest Investments')
        fig,ax = plt.subplots()
        ax.bar(big_series.index,big_series.values)
        st.pyplot(fig)

    with col2:
        verical_serise = df[df['investors'].str.contains(investor)].groupby('vertical')['amount'].sum()
        st.subheader('Sectors Invested In')
        fig1,ax1 = plt.subplots()
        ax1.pie(verical_serise,labels=verical_serise.index,autopct="%0.01f%%")

        st.pyplot(fig1)

    col3,col4 = st.columns(2)
    with col3:

        city =  df[df['investors'].str.contains(investor)].groupby('city')['amount'].sum()
        st.subheader('City Invested In')
        fig,ax = plt.subplots()
        ax.pie(city,labels=city.index)
        st.pyplot(fig)

    with col4:
        stage = df[df['investors'].str.contains(investor)].groupby('round')['amount'].sum()
        st.subheader('Stage Invested In')
        fig1,ax1 = plt.subplots()
        ax1.pie(stage,labels=stage.index,autopct="%0.01f%%")

        st.pyplot(fig1)
    df['year'] = df['date'].dt.year
    year_series = df[df['investors'].str.contains(investor)].groupby('year')['amount'].sum()
    st.subheader('YoY Investment')
    fig5,ax5 = plt.subplots()
    ax5.plot(year_series.index,year_series.values)
    st.pyplot(fig5)

st.sidebar.title("Startup Funding Analysis")

option = st.sidebar.selectbox('Select One',['Overall Analysis','Startup','Investor'])
if option=='Overall Analysis':
    load_overall_analysis()

elif option=='Startup':
    st.sidebar.selectbox("Select Startup",sorted(df['startup'].unique().tolist()))
    st.title("Startup Analysis")
    btn1 = st.sidebar.button("Find Startup Details")
else:
    selected_investor = st.sidebar.selectbox("Select Investor",sorted(set(df['investors'].str.split(',').sum())) )
    st.title("Investor Analysis")
    btn2 = st.sidebar.button("Find Investor Details")
    if btn2:
        load_investors(selected_investor)