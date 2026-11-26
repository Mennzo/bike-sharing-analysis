import streamlit as st
import pandas as pd
import plotly.express as px
from analysis import load_data

st.set_page_config(page_title='Bike Sharing Analytics', page_icon='🚲', layout='wide')
df = load_data()
st.title('🚲 Bike Sharing Analytics')
st.caption('Capital Bikeshare | 2011–2012')
st.write('Explore rental trends, weather conditions and rider types.')

# Filters
st.sidebar.header('Filters')
years = st.sidebar.multiselect('Year', [2011, 2012], default=[2011, 2012])
seasons = st.sidebar.multiselect('Season', df['Season'].unique(), default=list(df['Season'].unique()))
weather = st.sidebar.multiselect('Weather', df['Weather'].unique(), default=list(df['Weather'].unique()))
filtered = df[df['Year'].isin(years)]
filtered = filtered[filtered['Season'].isin(seasons)]
filtered = filtered[filtered['Weather'].isin(weather)]

if filtered.empty:
    st.warning('No data matches your filters.')
    st.stop()

# Key performance indicators
total = filtered['cnt'].sum()
average = filtered['cnt'].mean()
hourly = filtered.groupby('hr')['cnt'].mean().reset_index()
peak = hourly.loc[hourly['cnt'].idxmax(), 'hr']
registered_share = filtered['registered'].sum() / total * 100
c1, c2, c3, c4 = st.columns(4)
c1.metric('Total Rentals', f'{total:,}')
c2.metric('Average Hourly Rentals', f'{average:.1f}')
c3.metric('Peak Hour', f'{peak:02d}:00')
c4.metric('Registered Share', f'{registered_share:.1f}%')

# Rental trends
st.header('Rental Trends')
yearly = filtered.groupby('Year')['cnt'].sum().reset_index()
yearly['Year'] = yearly['Year'].astype(str)
monthly = filtered.groupby('Month')['cnt'].sum().reset_index()
a, b = st.columns(2)
a.plotly_chart(px.bar(yearly, x='Year', y='cnt', title='Total Rentals by Year', labels={'cnt': 'Rentals'}), use_container_width=True)
b.plotly_chart(px.line(monthly, x='Month', y='cnt', markers=True, title='Monthly Rental Trend', labels={'cnt': 'Rentals'}), use_container_width=True)
st.plotly_chart(px.line(hourly, x='hr', y='cnt', markers=True, title='Average Rentals by Hour', labels={'hr': 'Hour', 'cnt': 'Average Rentals'}), use_container_width=True)

# Season and weather comparisons
st.header('Season and Weather')
seasonal = filtered.groupby('Season')['cnt'].mean().reset_index()
conditions = filtered.groupby('Weather')['cnt'].mean().reset_index()
a, b = st.columns(2)
a.plotly_chart(px.bar(seasonal, x='Season', y='cnt', title='Average Rentals by Season', labels={'cnt': 'Average Rentals'}), use_container_width=True)
b.plotly_chart(px.bar(conditions, x='Weather', y='cnt', title='Average Rentals by Weather', labels={'cnt': 'Average Rentals'}), use_container_width=True)
st.caption('Averages are calculated per recorded hour. Some weather categories have very few records.')

# Rider types
st.header('Rider Types')
users = pd.DataFrame({'Rider Type': ['Casual', 'Registered'], 'Rentals': [filtered['casual'].sum(), filtered['registered'].sum()]})
st.plotly_chart(px.pie(users, names='Rider Type', values='Rentals', title='Rental Share by Rider Type'), use_container_width=True)

# Conclusions based on the selected data
st.header('Conclusion')
best_season = seasonal.loc[seasonal['cnt'].idxmax(), 'Season']
best_weather = conditions.loc[conditions['cnt'].idxmax(), 'Weather']
st.write(f'The busiest hour on average is {peak:02d}:00.')
st.write(f'{best_season} has the highest average rentals among the selected seasons.')
st.write(f'{best_weather} has the highest average rentals among the selected weather conditions.')
st.write(f'Registered riders account for {registered_share:.1f}% of selected rentals.')
if len(yearly) == 2:
    growth = (yearly['cnt'].iloc[1] - yearly['cnt'].iloc[0]) / yearly['cnt'].iloc[0] * 100
    st.write(f'Selected rentals changed by {growth:.1f}% from 2011 to 2012.')
st.caption('Source: UCI Bike Sharing Dataset (2013), Hadi Fanaee-T, CC BY 4.0. https://doi.org/10.24432/C5W894')
