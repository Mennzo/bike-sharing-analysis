# Bike Sharing Analytics

A Streamlit dashboard exploring hourly bike rentals in Washington, DC, during 2011–2012. It includes year, season and weather filters, four KPIs, six charts and conclusions based on the selected data.

## Run locally

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

Run `python analysis.py` to inspect data quality and exploratory statistics.

Annual and monthly charts show total rentals. Hour, season and weather comparisons use average rentals per observed hour. Rider counts represent rentals, not unique people. Season labels follow the supplied UCI description.

## Source

Fanaee-T, H. (2013). Bike Sharing [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5W894. CC BY 4.0.

## Deployment

Upload the files to a public GitHub repository and select `app.py` on Streamlit Community Cloud.
