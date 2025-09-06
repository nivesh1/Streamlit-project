import streamlit as st
import yfinance as yf
import datetime
st.title("Stock Price Viewer")
dic = {"Apple": "APPL", "Microsoft":"MSFT", "Alphabet": "GOOGL"}
start_date = st.date_input("enter the start", datetime.date(2023, 10, 20))
end_date = st.date_input("enter the end", datetime.date(2024, 10, 20))
symbol = st.text_input("Enter Stock Ticker", "MSFT")
ticker_data = yf.Ticker(symbol)
ticker_df = ticker_data.history(start= start_date, end=end_date)

st.dataframe(ticker_df)
st.line_chart(ticker_df.Close)