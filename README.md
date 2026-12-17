# Python GitHub Repository Explorer

A multi page Streamlit app for exploring, filtering, managing, and analysing repositories from the Python organisation on GitHub. It is built for coursework users who want account login, interactive data tables and charts, record editing and an AI assistant to ask questions about the dataset.

**Data:** GitHub REST API — Python organisation repositories (`https://api.github.com/orgs/python/repos`), saved to `DATA/raw.csv` and loaded into `DATA/app.db`.

## Run it

```bash
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app
